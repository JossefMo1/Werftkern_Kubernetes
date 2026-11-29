"""Signed same-schema host package updates, with persisted phases and recovery.

The lock in the control plane deliberately does not expire: the next operator
must inspect an interrupted update instead of allowing concurrent host updates.
"""
from __future__ import annotations
import os, pathlib, re, secrets, shutil, time
from . import readiness
from .common import Blocked, command_json, digest_file, host_preflight, lock, parse_json, read_json, run, write_json

ROOT=pathlib.Path("/var/lib/werftkern")
CONFIG=pathlib.Path("/etc/werftkern")

# A recovery command is only valid for an interrupted update.  Completed or
# unknown journals must fail closed before any verification or host mutation.
RECOVERABLE_PHASES=frozenset({
    "prepared", "frozen", "backed-up", "stopping", "installing", "installed",
    "awaiting-runtime-qualification", "explicit-recovery",
    "runtime-verified-unlock-pending",
})

ALLOWED_RECOVERY_SERVICES=frozenset({"werftkern-control", "werftkern-agent"})
VERSION_RE = re.compile(r"^[0-9]+\.[0-9]+\.[0-9]+(?:[-~][a-z0-9.]+)?$")
SHA256_RE = re.compile(r"^[a-f0-9]{64}$")

def _recovery_operation_id(value):
    if not isinstance(value, str) or not re.fullmatch("[a-f0-9]{32}", value):
        raise Blocked("RECOVERY_OPERATION_ID_INVALID")
    return value

def _recovery_target(value):
    if type(value) is not dict:
        raise Blocked("RECOVERY_TARGET_INVALID")
    if any(
        not isinstance(value.get(key), str)
        or not VERSION_RE.fullmatch(value[key])
        for key in ("version", "packageVersion")
    ):
        raise Blocked("RECOVERY_TARGET_INVALID")
    if value.get("format") != "werftkern-release/v1":
        raise Blocked("RECOVERY_TARGET_INVALID")
    if not isinstance(value.get("packageSha256"), str) or not SHA256_RE.fullmatch(value["packageSha256"]):
        raise Blocked("RECOVERY_TARGET_INVALID")
    if value.get("architecture") != "amd64":
        raise Blocked("RECOVERY_TARGET_INVALID")
    sources = value.get("sources")
    if type(sources) is not list or not 0 < len(sources) <= 20 or any(
        not isinstance(source, str) or not VERSION_RE.fullmatch(source) for source in sources
    ):
        raise Blocked("RECOVERY_TARGET_INVALID")
    if len(sources) != len(set(sources)):
        raise Blocked("RECOVERY_TARGET_INVALID")
    return value

def _require_version_transition(source, target, error):
    """Reject a journal or target that cannot represent an actual transition."""
    if not isinstance(source, str) or not isinstance(target, str) or source == target:
        raise Blocked(error)

def _recovery_source_version(value):
    """Validate the recorded pre-update package version before recovery/finish.

    The journal is durable operator input. A missing or malformed source
    version must not be treated as an unknown source that happens to pass
    the package allow-list check; it would make upgrade evidence ambiguous.
    """
    if not isinstance(value, str) or not VERSION_RE.fullmatch(value):
        raise Blocked("RECOVERY_SOURCE_VERSION_INVALID")
    return value

def _recovery_services(value):
    if type(value) is not list or len(value) > len(ALLOWED_RECOVERY_SERVICES):
        raise Blocked("RECOVERY_SERVICE_LIST_INVALID")
    for service in value:
        if type(service) is not str or service not in ALLOWED_RECOVERY_SERVICES:
            raise Blocked("RECOVERY_SERVICE_NOT_ALLOWED")
    if len(value) != len(set(value)):
        raise Blocked("RECOVERY_SERVICE_LIST_INVALID")
    return value

def _recovery_cluster_id_value(value):
    if not isinstance(value, str) or not re.fullmatch("[a-f0-9]{32}", value):
        raise Blocked("RECOVERY_CLUSTER_ID_INVALID")
    return value


def _recovery_cluster_id(journal):
    """Bind an interrupted update journal to this controller identity."""
    cluster = _recovery_cluster_id_value(journal.get("clusterId"))
    try:
        admin = read_json(CONFIG / "admin.json", private=True)
    except (Blocked, OSError, ValueError):
        raise Blocked("RECOVERY_CONTROLLER_IDENTITY_UNAVAILABLE") from None
    if not isinstance(admin, dict) or admin.get("clusterId") != cluster:
        raise Blocked("RECOVERY_CLUSTER_ID_MISMATCH")
    return cluster

def _verified_manifest(raw):
    """Validate the verifier response before any caller dereferences it.

    The Go verifier authenticates the release bytes, but this Python boundary
    still consumes an external process response.  Keep malformed, truncated or
    schema-incompatible output on the controlled ``Blocked`` path instead of
    leaking JSON/type exceptions into upgrade orchestration.
    """
    try:
        value = parse_json(raw)
    except (TypeError, ValueError, UnicodeError):
        raise Blocked("RELEASE_VERIFICATION_INVALID") from None
    if type(value) is not dict:
        raise Blocked("RELEASE_VERIFICATION_INVALID")
    if value.get("format") != "werftkern-release/v1":
        raise Blocked("RELEASE_VERIFICATION_INVALID")
    for key in ("version", "packageVersion"):
        if not isinstance(value.get(key), str) or not VERSION_RE.fullmatch(value[key]):
            raise Blocked("RELEASE_VERIFICATION_INVALID")
    if not isinstance(value.get("packageSha256"), str) or not SHA256_RE.fullmatch(value["packageSha256"]):
        raise Blocked("RELEASE_VERIFICATION_INVALID")
    if type(value.get("stateSchema")) is not int or value["stateSchema"] != 2:
        raise Blocked("RELEASE_VERIFICATION_INVALID")
    if value.get("architecture") != "amd64":
        raise Blocked("RELEASE_VERIFICATION_INVALID")
    sources = value.get("sources")
    if type(sources) is not list or not 0 < len(sources) <= 20 or any(
        not isinstance(source, str) or not VERSION_RE.fullmatch(source) for source in sources
    ):
        raise Blocked("RELEASE_VERIFICATION_INVALID")
    if len(sources) != len(set(sources)):
        raise Blocked("RELEASE_VERIFICATION_INVALID")
    return value


def verify(package, manifest, signature, key, runner=run):
    raw = runner(["werft", "release", "verify", "--manifest", str(manifest),
                  "--signature", str(signature), "--public-key", str(key),
                  "--package", str(package)])
    return _verified_manifest(raw)

def _status_after_restart(runner=run, timeout=90, sleeper=time.sleep):
    """Wait for the local API to return after a controlled service restart.

    systemd reports a process as started before the mTLS listener and its etcd
    state are necessarily ready.  A single immediate status probe therefore
    turns a healthy update into a false failure.  Retry only the process-level
    readiness errors for a bounded window; malformed/semantic responses still
    fail closed in their normal caller.
    """
    deadline = time.monotonic() + timeout
    while True:
        remaining = deadline - time.monotonic()
        try:
            return runner(["werft", "status", "--json"], timeout=max(1, min(30, int(remaining))))
        except Blocked as error:
            if not str(error).startswith(("COMMAND_FAILED:werft", "COMMAND_TIMEOUT:werft")) or remaining <= 0:
                raise
            sleeper(min(1.0, remaining))

def apply(package,manifest,signature,key,confirm,runner=run):
    host_preflight()
    m=verify(package,manifest,signature,key,runner)
    if confirm!=m["version"]:raise Blocked("EXACT_TARGET_VERSION_CONFIRMATION_REQUIRED")
    current=runner(["dpkg-query","-W","-f=${Version}","werftkern"]).decode().strip()
    if current not in m["sources"]:raise Blocked("UPGRADE_SOURCE_VERSION_NOT_ALLOWED")
    _require_version_transition(current, m["packageVersion"], "UPGRADE_TARGET_VERSION_UNCHANGED")
    package_version=runner(["dpkg-deb","-f",str(package),"Version"]).decode().strip()
    package_name=runner(["dpkg-deb","-f",str(package),"Package"]).decode().strip()
    if package_name!="werftkern" or package_version!=m["packageVersion"]:raise Blocked("PACKAGE_MANIFEST_IDENTITY_MISMATCH")
    if not (CONFIG/"admin.json").exists():raise Blocked("CONTROLLER_HOST_REQUIRED_WORKER_UPGRADES_NOT_AUTOMATED")
    with lock(ROOT/"update.lock"):
        home=(ROOT/"updates")/m["packageSha256"]
        if home.exists():raise Blocked("UPDATE_JOURNAL_EXISTS_USE_RECOVERY_NOT_REAPPLY")
        # Validate the controller response before creating the staging
        # directory or copying the package.  A truncated/non-object response
        # must not leave an orphaned update directory without a journal.
        observed=command_json(runner(["werft","status","--json"]), error="SOURCE_STATUS_INVALID")
        cluster=observed.get("clusterId", "")
        if not isinstance(cluster,str) or len(cluster)!=32 or any(c not in "0123456789abcdef" for c in cluster):raise Blocked("SOURCE_CLUSTER_ID_REQUIRED")
        home.mkdir(mode=0o700,parents=True)
        copied=home/"target.deb";shutil.copyfile(package,copied);os.chmod(copied,0o600)
        if digest_file(copied)!=m["packageSha256"]:raise Blocked("STAGED_PACKAGE_CHANGED")
        operation=secrets.token_hex(16)
        state={"format":"werftkern-host-update/v1","id":operation,"clusterId":cluster,"from":current,"target":m,"phase":"prepared","package":str(copied)}
        journal=home/"journal.json";write_json(journal,state,exclusive=True)
        runner(["werft","maintenance","on","--id",operation,"--reason","signed-host-upgrade"])
        state["phase"]="frozen";write_json(journal,state)
        runner(["werft","backup","create","--out",str(home/"config.backup"),"--key-file",str(home/"backup.key")],timeout=120)
        # Backup is logical only. Existing process/data writes are not rolled back.
        state["phase"]="backed-up";write_json(journal,state)
        active=[]
        for service in ("werftkern-control","werftkern-agent"):
            try:runner(["systemctl","is-active","--quiet",service]);active.append(service)
            except Blocked:pass
        state["services"]=active;state["phase"]="stopping";write_json(journal,state)
        for service in active:runner(["systemctl","stop",service])
        state["phase"]="installing";write_json(journal,state)
        # dpkg does not fetch additional dependencies; change fails visibly if unmet.
        runner(["dpkg","--install",str(copied)],timeout=600)
        state["phase"]="installed";write_json(journal,state)
        for service in active:runner(["systemctl","start",service])
        # Recovery remains frozen if verification fails. No automatic state downgrade.
        _status_after_restart(runner, timeout=90)
        installed=runner(["dpkg-query","-W","-f=${Version}","werftkern"]).decode().strip()
        if installed!=m["packageVersion"]:raise Blocked("INSTALLED_VERSION_MISMATCH")
        state["phase"]="awaiting-runtime-qualification";write_json(journal,state)
        return state

def recover(journal_path,package,manifest,signature,key,confirm,runner=run):
    """Explicit same-schema forward repair or rollback with another signed package."""
    host_preflight()
    old=read_json(journal_path,private=True)
    phase=old.get("phase")
    if not isinstance(phase,str) or phase not in RECOVERABLE_PHASES:
        raise Blocked("RECOVERY_PHASE_NOT_INTERRUPTED")
    # Validate journal-controlled service targets before any verification,
    # maintenance mutation, or phase write. An inconsistent journal must not
    # strand the cluster in explicit-recovery.
    services=_recovery_services(old.get("services", []))
    if old.get("format")!="werftkern-host-update/v1" or confirm!=old.get("id"):raise Blocked("RECOVERY_OPERATION_CONFIRMATION_REQUIRED")
    _recovery_cluster_id(old)
    _recovery_operation_id(old.get("id"))
    target=_recovery_target(old.get("target"))
    _recovery_source_version(old.get("from"))
    m=verify(package,manifest,signature,key,runner)
    if m["stateSchema"]!=target["stateSchema"]:raise Blocked("STATE_SCHEMA_DOWNGRADE_FORBIDDEN")
    _require_version_transition(old["from"], target["packageVersion"], "RECOVERY_TARGET_VERSION_UNCHANGED")
    actual=runner(["dpkg-query","-W","-f=${Version}","werftkern"]).decode().strip()
    if actual not in (old["from"], target["packageVersion"]):
        raise Blocked("RECOVERY_INSTALLED_VERSION_UNEXPECTED")
    if actual not in m["sources"]:raise Blocked("RECOVERY_SOURCE_VERSION_NOT_ALLOWED")
    if not pathlib.Path(journal_path).parent.joinpath("config.backup").is_file():raise Blocked("PREUPDATE_BACKUP_MISSING")
    with lock(ROOT/"update.lock"):
        runner(["werft","maintenance","on","--id",old["id"],"--reason","signed-host-recovery"])
        old["phase"]="explicit-recovery";write_json(journal_path,old)
        staged=pathlib.Path(journal_path).parent/("repair-"+m["packageSha256"]+".deb")
        if not staged.exists():shutil.copyfile(package,staged);os.chmod(staged,0o600)
        if digest_file(staged)!=m["packageSha256"]:raise Blocked("RECOVERY_PACKAGE_CHANGED")
        pv=runner(["dpkg-deb","-f",str(staged),"Version"]).decode().strip()
        pn=runner(["dpkg-deb","-f",str(staged),"Package"]).decode().strip()
        if pv!=m["packageVersion"] or pn!="werftkern":raise Blocked("RECOVERY_PACKAGE_IDENTITY_MISMATCH")
        for service in services:runner(["systemctl","stop",service])
        runner(["dpkg","--install",str(staged)],timeout=600)
        for service in services:runner(["systemctl","start",service])
        _status_after_restart(runner, timeout=90)
        old["phase"]="awaiting-runtime-qualification";old["recoveryTarget"]=m;write_json(journal_path,old)
        return old


def finish(journal_path, confirm, runner=run, sleeper=time.sleep):
    """Explicit completion; three independent fresh heartbeat observations.

    Installation/recovery NEVER releases the cluster freeze itself. A failed
    sample leaves the durable journal and lock untouched. Application-specific
    business validation remains an independent acceptance gate.
    """
    host_preflight()
    with lock(ROOT/"update.lock"):
        j=read_json(journal_path,private=True)
        if j.get("format")!="werftkern-host-update/v1" or j.get("id")!=confirm or j.get("phase") not in ("awaiting-runtime-qualification", "runtime-verified-unlock-pending", "completed-runtime-verified"):
            raise Blocked("UPDATE_NOT_AWAITING_QUALIFICATION")
        if j["phase"] == "completed-runtime-verified":
            return j  # historical receipt; no fresh health claim or mutation
        _recovery_operation_id(j.get("id"))
        _recovery_cluster_id_value(j.get("clusterId"))
        pending = j["phase"] == "runtime-verified-unlock-pending"
        # The durable service allow-list is part of the qualification
        # boundary. A truncated or tampered journal must not silently turn
        # finish into a controller-only health check and then unlock the
        # cluster without proving the services that were stopped are active.
        if "services" not in j:
            raise Blocked("RECOVERY_SERVICE_LIST_INVALID")
        services = _recovery_services(j["services"])
        target=_recovery_target(j.get("recoveryTarget") or j.get("target"))
        source=_recovery_source_version(j.get("from"))
        _require_version_transition(source, target["packageVersion"], "RECOVERY_TARGET_VERSION_UNCHANGED")
        installed=runner(["dpkg-query","-W","-f=${Version}","werftkern"]).decode().strip()
        if installed!=target["packageVersion"]:raise Blocked("INSTALLED_VERSION_MISMATCH")
        version=runner(["werft","version"]).decode().splitlines()
        if not version or version[0]!="Werftkern "+target["version"]:raise Blocked("BINARY_VERSION_MISMATCH")
        for service in services:
            runner(["systemctl","is-active","--quiet",service])
        # Require every configured control endpoint to serve the exact target;
        # an API client's normal failover cannot substitute for peer verification.
        health=command_json(runner(["werft","health","--all","--json","--expected-version",target["version"]],timeout=90), error="CONTROLLER_HEALTH_INVALID")
        controllers=health.get("controllers")
        if health.get("clusterId")!=j.get("clusterId") or not isinstance(controllers,list) or not controllers:
            raise Blocked("ALL_CONTROLLER_HEALTH_EVIDENCE_REQUIRED")
        for c in controllers:
            if not isinstance(c,dict) or c.get("status")!="ready" or c.get("version")!=target["version"] or c.get("stateSchema")!=target["stateSchema"] or c.get("clusterId")!=j["clusterId"]:
                raise Blocked("CONTROLLER_TARGET_NOT_VERIFIED")
        previous=None
        lock_seen = None
        for sample in range(3):
            state=command_json(runner(["werft","status","--json"],timeout=30), error="CONTROLLER_STATUS_INVALID")
            observed_lock = state.get("maintenanceId", "")
            # Only a persisted unlock intent authorizes empty-lock ACK recovery.
            if observed_lock != j["id"] and not (pending and observed_lock == ""):
                raise Blocked("UPDATE_MAINTENANCE_OWNER_CHANGED")
            if lock_seen is not None and observed_lock != lock_seen:
                raise Blocked("UPDATE_MAINTENANCE_CHANGED_DURING_OBSERVATION")
            lock_seen = observed_lock
            current=readiness.check(state,j.get("clusterId"),observed_lock,target["version"],target["stateSchema"])
            readiness.advanced(previous,current)
            previous=current
            if sample<2:sleeper(6)
        # Persist intent before unlocking; retry reconciles an empty/owned lock.
        # A different owner is never overridden or released.
        j["runtimeObservations"]=3
        j["controllersVerified"]=len(controllers)
        j["phase"]="runtime-verified-unlock-pending";write_json(journal_path,j)
        if lock_seen == j["id"]:
            runner(["werft","maintenance","off","--id",j["id"],"--reason","verified-host-upgrade"])
        else:
            j["unlockAcknowledgementRecovered"] = True
        j["phase"]="completed-runtime-verified"
        j["businessValidation"]="not-performed"
        write_json(journal_path,j)
        return j

def rollback(journal_path, package, manifest, signature, key, confirm, runner=run):
    """Apply an explicitly verified same-host rollback package.

    Rollback is only valid after a forward package reached runtime-verified
    state. The original journal and encrypted pre-update backup remain the
    authority; no implicit downgrade or schema change is permitted. The
    method intentionally stops at "awaiting-runtime-qualification" so the
    normal three-sample qualification/finish gate is reused.
    """
    host_preflight()
    old = read_json(journal_path, private=True)
    if old.get("format") != "werftkern-host-update/v1" or old.get("id") != confirm:
        raise Blocked("ROLLBACK_OPERATION_CONFIRMATION_REQUIRED")
    phase = old.get("phase")
    if phase not in {"completed-runtime-verified", "awaiting-runtime-qualification",
                     "runtime-verified-unlock-pending"}:
        raise Blocked("ROLLBACK_PHASE_NOT_QUALIFIED")
    _recovery_operation_id(old.get("id"))
    _recovery_cluster_id(old)
    services = _recovery_services(old.get("services", []))
    original_target = _recovery_target(old.get("target"))
    original_source = _recovery_source_version(old.get("from"))
    _require_version_transition(original_source, original_target["packageVersion"],
                                "ROLLBACK_TARGET_VERSION_UNCHANGED")
    current = runner(["dpkg-query", "-W", "-f=" + "$" + "{Version}", "werftkern"]).decode().strip()
    if current != original_target["packageVersion"]:
        raise Blocked("ROLLBACK_CURRENT_VERSION_NOT_TARGET")
    m = verify(package, manifest, signature, key, runner)
    if m["stateSchema"] != original_target["stateSchema"]:
        raise Blocked("STATE_SCHEMA_DOWNGRADE_FORBIDDEN")
    if current not in m["sources"]:
        raise Blocked("ROLLBACK_SOURCE_VERSION_NOT_ALLOWED")
    _require_version_transition(current, m["packageVersion"],
                                "ROLLBACK_TARGET_VERSION_UNCHANGED")
    backup = pathlib.Path(journal_path).parent / "config.backup"
    if not backup.is_file():
        raise Blocked("PREUPDATE_BACKUP_MISSING")
    with lock(ROOT / "update.lock"):
        runner(["werft", "maintenance", "on", "--id", old["id"],
                "--reason", "signed-host-rollback"])
        old["phase"] = "explicit-recovery"
        old["rollbackFrom"] = current
        old["rollbackTarget"] = m
        old["target"] = m
        old["from"] = current
        write_json(journal_path, old)
        staged = pathlib.Path(journal_path).parent / (
            "rollback-" + m["packageSha256"] + ".deb")
        if not staged.exists():
            shutil.copyfile(package, staged)
            os.chmod(staged, 0o600)
        if digest_file(staged) != m["packageSha256"]:
            raise Blocked("ROLLBACK_PACKAGE_CHANGED")
        package_version = runner(["dpkg-deb", "-f", str(staged), "Version"]).decode().strip()
        package_name = runner(["dpkg-deb", "-f", str(staged), "Package"]).decode().strip()
        if package_name != "werftkern" or package_version != m["packageVersion"]:
            raise Blocked("ROLLBACK_PACKAGE_IDENTITY_MISMATCH")
        for service in services:
            runner(["systemctl", "stop", service])
        runner(["dpkg", "--install", str(staged)], timeout=600)
        for service in services:
            runner(["systemctl", "start", service])
        _status_after_restart(runner, timeout=90)
        installed = runner(["dpkg-query", "-W", "-f=" + "$" + "{Version}", "werftkern"]).decode().strip()
        if installed != m["packageVersion"]:
            raise Blocked("ROLLBACK_INSTALLED_VERSION_MISMATCH")
        old["recoveryTarget"] = m
        old["phase"] = "awaiting-runtime-qualification"
        write_json(journal_path, old)
        return old
