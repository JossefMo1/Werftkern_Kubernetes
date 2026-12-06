#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
# Paired version overrides are intentionally limited to upgrade-lab package generation.
# The separate RC mode derives both versions from an exact Git tag event and refuses
# mutable branches, dirty trees, mismatched refs and user-supplied version overrides.
release_version="0.2.0-dev.4"
package_version="0.2.0~dev4"
candidate_tag=""
if [[ -n "${WERFT_NATIVE_RC_TAG:-}" ]]; then
  [[ -z "${WERFT_RELEASE_VERSION+x}" && -z "${WERFT_PACKAGE_VERSION+x}" ]] || {
    echo 'WERFT_NATIVE_RC_TAG cannot be combined with version overrides' >&2
    exit 2
  }
  [[ "$WERFT_NATIVE_RC_TAG" =~ ^v([0-9]+\.[0-9]+\.[0-9]+)-rc\.([1-9][0-9]*)$ ]] || {
    echo 'WERFT_NATIVE_RC_TAG must match v<major>.<minor>.<patch>-rc.<positive-number>' >&2
    exit 2
  }
  rc_core="${BASH_REMATCH[1]}"
  rc_number="${BASH_REMATCH[2]}"
  [[ "${GITHUB_REF_TYPE:-}" == tag \
    && "${GITHUB_REF_NAME:-}" == "$WERFT_NATIVE_RC_TAG" \
    && "${GITHUB_REF:-}" == "refs/tags/$WERFT_NATIVE_RC_TAG" ]] || {
    echo 'WERFT_NATIVE_RC_TAG requires the matching GitHub tag event' >&2
    exit 2
  }
  tag_commit="$(git rev-parse "$WERFT_NATIVE_RC_TAG^{commit}" 2>/dev/null || true)"
  head_commit="$(git rev-parse HEAD 2>/dev/null || true)"
  [[ "$tag_commit" =~ ^[0-9a-f]{40}$ && "$tag_commit" == "$head_commit" ]] || {
    echo 'WERFT_NATIVE_RC_TAG must resolve to the checked-out commit' >&2
    exit 2
  }
  expected_epoch="$(git show -s --format=%ct "$head_commit" 2>/dev/null || true)"
  [[ "${SOURCE_DATE_EPOCH:-}" =~ ^[0-9]+$ && "$SOURCE_DATE_EPOCH" == "$expected_epoch" ]] || {
    echo 'Native RC builds require SOURCE_DATE_EPOCH from the tagged commit' >&2
    exit 2
  }
  [[ -z "$(git status --porcelain 2>/dev/null || true)" ]] || {
    echo 'Native RC builds require a clean source tree' >&2
    exit 2
  }
  candidate_tag="$WERFT_NATIVE_RC_TAG"
  release_version="${rc_core}-rc.${rc_number}"
  package_version="${rc_core}~rc${rc_number}"
elif [[ -n "${WERFT_RELEASE_VERSION+x}" || -n "${WERFT_PACKAGE_VERSION+x}" ]]; then
  [[ -n "${WERFT_RELEASE_VERSION:-}" && -n "${WERFT_PACKAGE_VERSION:-}" ]] || {
    echo 'WERFT_RELEASE_VERSION and WERFT_PACKAGE_VERSION must be provided together' >&2
    exit 2
  }
  release_version="$WERFT_RELEASE_VERSION"
  package_version="$WERFT_PACKAGE_VERSION"
fi
if [[ ! "$release_version" =~ ^[0-9]+\.[0-9]+\.[0-9]+-[a-z0-9][a-z0-9.+-]*$ ]]; then
  echo 'WERFT_RELEASE_VERSION must match <major>.<minor>.<patch>-<label>' >&2
  exit 2
fi
if [[ ! "$package_version" =~ ^[0-9]+\.[0-9]+\.[0-9]+~[a-z0-9][a-z0-9.+~-]*$ ]]; then
  echo 'WERFT_PACKAGE_VERSION must match <major>.<minor>.<patch>~<label>' >&2
  exit 2
fi
release_core="${release_version%%-*}"
package_core="${package_version%%~*}"
[[ "$release_core" == "$package_core" ]] || {
  echo 'WERFT_RELEASE_VERSION and WERFT_PACKAGE_VERSION must share the same numeric version' >&2
  exit 2
}
package_path="dist/werftkern_${package_version}_amd64.deb"
for tool in go python3 dpkg-deb; do command -v "$tool" >/dev/null || { echo "Missing build dependency: $tool" >&2; exit 1; }; done
compiler="$(go env GOVERSION)"
# An up-to-date supported compiler is a release requirement. The explicit override
# only creates an unqualified laboratory artifact; it never turns it into a release.
if [[ ! "$compiler" =~ ^go1\.(2[6-9]|[3-9][0-9])\. ]]; then
  if [[ "${WERFT_ALLOW_UNSUPPORTED_TOOLCHAIN:-}" != 1 ]]; then
    echo 'Use a current supported Go toolchain (at least Go 1.26). For an isolated lab build only: WERFT_ALLOW_UNSUPPORTED_TOOLCHAIN=1' >&2
    exit 1
  fi
  echo "WARNING: unqualified laboratory build with $compiler" >&2
fi
mkdir -p build dist
commit="$(git rev-parse HEAD 2>/dev/null || printf uncommitted)"
dirty=false
[[ -z "$(git status --porcelain 2>/dev/null || true)" ]] || dirty=true

# A release build must be reproducible from an explicit source timestamp.  Keep
# the wall clock fallback for local exploratory builds, but never let it look
# like release evidence: CI and release tooling always provide
# SOURCE_DATE_EPOCH from the candidate commit.
if [[ -n "${SOURCE_DATE_EPOCH:-}" ]]; then
  [[ "$SOURCE_DATE_EPOCH" =~ ^[0-9]+$ ]] || {
    echo 'SOURCE_DATE_EPOCH must be an integer Unix timestamp' >&2
    exit 2
  }
  source_epoch="$SOURCE_DATE_EPOCH"
else
  source_epoch="$(date +%s)"
fi
time="$(date -u -d "@$source_epoch" +%Y-%m-%dT%H:%M:%SZ)"
build_flags=(-trimpath -buildvcs=false)
CGO_ENABLED=0 GOOS=linux GOARCH=amd64 go build "${build_flags[@]}" -ldflags="-s -w -X github.com/JossefMo1/Werftkern_Kubernetes/internal/cli.BuildCommit=$commit -X github.com/JossefMo1/Werftkern_Kubernetes/internal/cli.BuildTime=$time -X github.com/JossefMo1/Werftkern_Kubernetes/internal/model.Version=$release_version" -o build/werft ./cmd/werft
CGO_ENABLED=0 GOOS=linux GOARCH=amd64 go build "${build_flags[@]}" -ldflags='-s -w' -o build/demo-server ./cmd/demo
python3 scripts/make-demo-image.py
stage="$(mktemp -d)"; trap 'rm -rf "$stage"' EXIT
install -d "$stage/DEBIAN" "$stage/usr/bin" "$stage/usr/lib/systemd/system" "$stage/usr/share/werftkern" "$stage/usr/share/doc/werftkern"
# Package data is immutable input; keep its parent non-writable for safefile trust checks.
chmod 0755 "$stage/usr/share/werftkern"
install -m 0755 build/werft "$stage/usr/bin/werft"
install -m 0755 scripts/werft-ops "$stage/usr/bin/werft-ops"
install -d "$stage/usr/lib/werftkern/ops/werftops"
install -m 0644 ops/werftops/*.py "$stage/usr/lib/werftkern/ops/werftops/"
install -m 0644 packaging/systemd/*.service "$stage/usr/lib/systemd/system/"
install -m 0644 build/demo-image.tar build/demo.json "$stage/usr/share/werftkern/"
for name in postinst prerm postrm; do install -m 0755 "packaging/$name" "$stage/DEBIAN/$name"; done
cat > "$stage/DEBIAN/control" <<CONTROL
Package: werftkern
Version: $package_version
Section: admin
Priority: optional
Architecture: amd64
Maintainer: Werftkern Development
Depends: ca-certificates, adduser, systemd, openssh-client, docker.io | docker-ce, etcd-server (>= 3.4), python3
Description: Native single-host Werftkern container orchestrator (qualification pending)
 Native controller, local worker, etcd persistence, mTLS and local dashboard.
 Target: Ubuntu 24.04 LTS amd64. Not production-qualified; no Kubernetes API.
CONTROL
for doc in LICENSE THIRD_PARTY_NOTICES.md third_party/go.LICENSE README.md SECURITY.md NOTICE.md docs/*.md; do
  [[ ! -f "$doc" ]] || install -D -m 0644 "$doc" "$stage/usr/share/doc/werftkern/$doc"
done
COMPILER="$compiler" COMMIT="$commit" DIRTY="$dirty" BUILDTIME="$time" RELEASE_VERSION="$release_version" PACKAGE_VERSION="$package_version" CANDIDATE_TAG="$candidate_tag" python3 - <<'PY'
import json, os, pathlib
candidate_tag = os.environ['CANDIDATE_TAG'] or None
pathlib.Path('build/BUILD-INFO.json').write_text(json.dumps({'version':os.environ['RELEASE_VERSION'],'packageVersion':os.environ['PACKAGE_VERSION'],'commit':os.environ['COMMIT'],'sourceDirty':os.environ['DIRTY']=='true','builtAt':os.environ['BUILDTIME'],'compiler':os.environ['COMPILER'],'target':'linux/amd64','releaseCandidate':candidate_tag is not None,'candidateTag':candidate_tag,'qualified':False,'signed':False,'externalGoModules':[],'ubuntuVMEndToEnd':'not-run-in-authoring-environment','runtimeAdapter':'docker-engine-http','controlPlane':'single-controller-local-worker-etcd','productionScope':'native-single-host-production','productionReady':False,'stateSchema':2,'archiveFormat':'WERFTVOL1','upgradeFromDev1':'explicit-offline-schema-migration-required','upgradeFromDev2':'same-schema-coordinated-offline-uniform-version-required','upgradeFromDev3':'bounded-signed-worker-waves-after-all-controllers-target-unqualified','workerBinaryCompatibility':'actual-dev3-and-dev4-agent-processes-with-Docker-etcd-fixtures','databaseHAAdapter':'native-Patroni-profile-not-live-qualified','pitrAdapter':'pgBackRest-no-real-WAL-proof','leafRenewal':'offline-issuer-combined-PEM-live-reload-local-TLS-tested'},indent=2)+'\n')
PY
install -m 0644 build/BUILD-INFO.json "$stage/usr/share/werftkern/"
# Normalize every package input timestamp and pass the same epoch to dpkg.  A
# caller that omits SOURCE_DATE_EPOCH still gets a useful lab artifact, but it
# is intentionally timestamped and therefore not reproducible evidence.
find "$stage" -exec touch -d "@$source_epoch" {} +
SOURCE_DATE_EPOCH="$source_epoch" dpkg-deb --root-owner-group --build "$stage" "$package_path"
python3 scripts/check-native-package-layout.py "$package_path"
cp build/BUILD-INFO.json dist/BUILD-INFO.json
cp build/demo.workload.json dist/demo.workload.json
sha256sum "$package_path" > dist/SHA256SUMS
printf 'Built unsigned experimental package %s. Clean Ubuntu VM qualification is still required.\n' "$package_path"
