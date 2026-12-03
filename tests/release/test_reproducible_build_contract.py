import pathlib
import unittest


ROOT = pathlib.Path(__file__).resolve().parents[2]
BUILD_SCRIPT = ROOT / "scripts" / "build-deb.sh"
WORKFLOW = ROOT / ".github" / "workflows" / "ci.yml"


class ReproducibleBuildContractTests(unittest.TestCase):
    def test_build_script_accepts_and_validates_source_date_epoch(self):
        content = BUILD_SCRIPT.read_text()
        self.assertIn('SOURCE_DATE_EPOCH', content)
        self.assertIn('source_epoch="$SOURCE_DATE_EPOCH"', content)
        self.assertIn('SOURCE_DATE_EPOCH must be an integer Unix timestamp', content)
        self.assertIn('date -u -d "@$source_epoch"', content)

    def test_upgrade_lab_version_overrides_are_paired_and_strict(self):
        content = BUILD_SCRIPT.read_text()
        self.assertIn('WERFT_RELEASE_VERSION and WERFT_PACKAGE_VERSION must be provided together', content)
        self.assertIn('WERFT_RELEASE_VERSION must match <major>.<minor>.<patch>-<label>', content)
        self.assertIn('WERFT_PACKAGE_VERSION must match <major>.<minor>.<patch>~<label>', content)
        self.assertIn('WERFT_RELEASE_VERSION and WERFT_PACKAGE_VERSION must share the same numeric version', content)
        self.assertIn('package_path="dist/werftkern_${package_version}_amd64.deb"', content)
        self.assertIn("'packageVersion':os.environ['PACKAGE_VERSION']", content)

    def test_rc_version_is_derived_only_from_matching_tag_event(self):
        content = BUILD_SCRIPT.read_text()
        self.assertIn('WERFT_NATIVE_RC_TAG requires the matching GitHub tag event', content)
        self.assertIn('WERFT_NATIVE_RC_TAG must resolve to the checked-out commit', content)
        self.assertIn('Native RC builds require a clean source tree', content)
        self.assertIn('Native RC builds require SOURCE_DATE_EPOCH from the tagged commit', content)
        self.assertIn('release_version="${rc_core}-rc.${rc_number}"', content)
        self.assertIn('package_version="${rc_core}~rc${rc_number}"', content)
        self.assertIn("'releaseCandidate':candidate_tag is not None", content)
        self.assertIn("'candidateTag':candidate_tag", content)

    def test_upgrade_lab_overrides_runtime_version_identity(self):
        build = BUILD_SCRIPT.read_text()
        model = (ROOT / "internal" / "model" / "model.go").read_text()
        self.assertIn("internal/model.Version=$release_version", build)
        self.assertIn('var Version = "0.2.0-dev.4"', model)

    def test_go_build_disables_implicit_vcs_metadata(self):
        content = BUILD_SCRIPT.read_text()
        self.assertIn('build_flags=(-trimpath -buildvcs=false)', content)
        self.assertIn('go build "${build_flags[@]}"', content)

    def test_package_inputs_and_dpkg_use_same_epoch(self):
        content = BUILD_SCRIPT.read_text()
        self.assertIn('find "$stage" -exec touch -d "@$source_epoch" {} +', content)
        self.assertIn('SOURCE_DATE_EPOCH="$source_epoch" dpkg-deb', content)

    def test_ci_derives_epoch_from_exact_candidate_and_compares_hashes(self):
        content = WORKFLOW.read_text()
        self.assertIn('epoch="$(git show -s --format=%ct "$GITHUB_SHA")"', content)
        self.assertIn('SOURCE_DATE_EPOCH="$epoch" bash scripts/build-deb.sh', content)
        self.assertIn('first_sha="$(sha256sum dist/werftkern_0.2.0~dev4_amd64.deb', content)
        self.assertIn('second_sha="$(sha256sum dist/werftkern_0.2.0~dev4_amd64.deb', content)
        self.assertIn('test "$first_sha" = "$second_sha"', content)
        self.assertIn('reproducible-build.json', content)
        self.assertIn('Build and inspect upgrade-lab baseline package (not production evidence)', content)
        self.assertIn('WERFT_RELEASE_VERSION=0.2.0-dev.3', content)
        self.assertIn('WERFT_PACKAGE_VERSION=0.2.0~dev3', content)
        self.assertIn('info["packageVersion"] == "0.2.0~dev3"', content)

    def test_test_release_rebuilds_native_package_from_same_candidate_epoch(self):
        workflow = (ROOT / ".github" / "workflows" / "test-release.yml").read_text()
        self.assertIn("Build the native Ubuntu package reproducibly", workflow)
        self.assertIn('epoch="$(git show -s --format=%ct "$SOURCE_SHA")"', workflow)
        self.assertIn('SOURCE_DATE_EPOCH="$epoch" bash scripts/build-deb.sh', workflow)
        self.assertIn('first_sha="$(sha256sum "$first" | awk', workflow)
        self.assertIn('second_sha="$(sha256sum "$second" | awk', workflow)
        self.assertIn('test "$first_sha" = "$second_sha"', workflow)
        self.assertIn('packageSha256', workflow)
        self.assertIn('reproducible-build.json', workflow)
        self.assertIn('reproducibleBuild', workflow)
        self.assertIn('release-assets/reproducible-build.json', workflow)



if __name__ == "__main__":
    unittest.main()
