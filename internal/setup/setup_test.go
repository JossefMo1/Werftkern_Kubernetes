package setup

import (
	"bytes"
	"github.com/JossefMo1/Werftkern_Kubernetes/internal/model"
	"net"
	"os"
	"path/filepath"
	"strings"
	"testing"
)
func TestEnsureDataRootCreatesTraversableDirectory(t *testing.T) {
	path := filepath.Join(t.TempDir(), "werftkern")
	if err := ensureDataRoot(path); err != nil {
		t.Fatalf("create data root: %v", err)
	}
	info, err := os.Stat(path)
	if err != nil {
		t.Fatal(err)
	}
	if !info.IsDir() || info.Mode().Perm() != 0750 {
		t.Fatalf("unexpected data root: mode=%v dir=%v", info.Mode().Perm(), info.IsDir())
	}
}

func TestEnsureDataRootRejectsSymlink(t *testing.T) {
	d := t.TempDir()
	target := filepath.Join(d, "target")
	if err := os.Mkdir(target, 0755); err != nil {
		t.Fatal(err)
	}
	link := filepath.Join(d, "werftkern")
	if err := os.Symlink(target, link); err != nil {
		t.Fatal(err)
	}
	if err := ensureDataRoot(link); err == nil || err.Error() != "DATA_DIRECTORY_INVALID" {
		t.Fatalf("symlink accepted: %v", err)
	}
}


func TestEnsureDataVolumeDirectoryCreatesPrivateDirectory(t *testing.T) {
	root := filepath.Join(t.TempDir(), "werftkern")
	if err := ensureDataRoot(root); err != nil {
		t.Fatalf("create data root: %v", err)
	}
	if err := ensureDataVolumeDirectory(root); err != nil {
		t.Fatalf("create volume root: %v", err)
	}
	info, err := os.Stat(filepath.Join(root, "volumes"))
	if err != nil {
		t.Fatal(err)
	}
	if !info.IsDir() || info.Mode().Perm() != 0700 {
		t.Fatalf("unexpected volume root: mode=%v dir=%v", info.Mode().Perm(), info.IsDir())
	}
}

func TestEnsureAgentDirectoryRepairsExistingMode(t *testing.T) {
	root := filepath.Join(t.TempDir(), "werftkern")
	if err := os.MkdirAll(filepath.Join(root, "agent"), 0777); err != nil {
		t.Fatal(err)
	}
	if err := ensureAgentDirectory(root); err != nil {
		t.Fatalf("repair agent directory: %v", err)
	}
	info, err := os.Stat(filepath.Join(root, "agent"))
	if err != nil {
		t.Fatal(err)
	}
	if !info.IsDir() || info.Mode().Perm() != 0700 {
		t.Fatalf("unexpected agent directory: mode=%v dir=%v", info.Mode().Perm(), info.IsDir())
	}
}

func TestEnsureAgentDirectoryRejectsSymlink(t *testing.T) {
	root := filepath.Join(t.TempDir(), "werftkern")
	if err := ensureDataRoot(root); err != nil {
		t.Fatal(err)
	}
	target := filepath.Join(t.TempDir(), "outside")
	if err := os.Mkdir(target, 0700); err != nil {
		t.Fatal(err)
	}
	if err := os.Symlink(target, filepath.Join(root, "agent")); err != nil {
		t.Fatal(err)
	}
	if err := ensureAgentDirectory(root); err == nil || err.Error() != "DATA_DIRECTORY_INVALID" {
		t.Fatalf("symlink accepted: %v", err)
	}
}

func TestEnsureDataVolumeDirectoryRejectsSymlink(t *testing.T) {
	d := t.TempDir()
	root := filepath.Join(d, "werftkern")
	if err := ensureDataRoot(root); err != nil {
		t.Fatal(err)
	}
	target := filepath.Join(d, "target")
	if err := os.Mkdir(target, 0700); err != nil {
		t.Fatal(err)
	}
	if err := os.Symlink(target, filepath.Join(root, "volumes")); err != nil {
		t.Fatal(err)
	}
	if err := ensureDataVolumeDirectory(root); err == nil || err.Error() != "DATA_DIRECTORY_INVALID" {
		t.Fatalf("symlink accepted: %v", err)
	}
}


func TestEnsureDiscoveryDirectoryCreatesPrivateDirectory(t *testing.T) {
	root := filepath.Join(t.TempDir(), "werftkern")
	if err := ensureDiscoveryDirectory(root, false); err != nil {
		t.Fatalf("create discovery directory: %v", err)
	}
	info, err := os.Stat(filepath.Join(root, "dns"))
	if err != nil {
		t.Fatal(err)
	}
	if !info.IsDir() || info.Mode().Perm() != 0700 {
		t.Fatalf("unexpected discovery directory: mode=%v dir=%v", info.Mode().Perm(), info.IsDir())
	}
}

func TestEnsureDiscoveryDirectoryRejectsSymlink(t *testing.T) {
	d := t.TempDir()
	root := filepath.Join(d, "werftkern")
	if err := ensureDataRoot(root); err != nil {
		t.Fatal(err)
	}
	target := filepath.Join(d, "outside")
	if err := os.Mkdir(target, 0700); err != nil {
		t.Fatal(err)
	}
	if err := os.Symlink(target, filepath.Join(root, "dns")); err != nil {
		t.Fatal(err)
	}
	if err := ensureDiscoveryDirectory(root, false); err == nil || err.Error() != "DATA_DIRECTORY_INVALID" {
		t.Fatalf("symlink accepted: %v", err)
	}
}

func TestLocalAddressRejectsForeignAndPublic(t *testing.T) {
	for _, s := range []string{"8.8.8.8", "169.254.169.254", "not-an-ip", "::1"} {
		if LocalAddress(s) {
			t.Fatal("accepted", s)
		}
	}
	if !LocalAddress("127.0.0.1") {
		t.Fatal("expected assigned loopback")
	}
}
func TestSuggestedAddressIsLocal(t *testing.T) {
	s := SuggestedIP()
	if net.ParseIP(s) == nil || !LocalAddress(s) {
		t.Fatal(s)
	}
}
func TestPreflightDoesNotMutateUnsupportedSystem(t *testing.T) {
	b, e := os.ReadFile("/etc/os-release")
	if e != nil {
		t.Fatal(e)
	}
	if !strings.Contains(string(b), "ID=ubuntu") {
		if Preflight() == nil {
			t.Fatal("unsupported system admitted")
		}
	}
}

func TestWorkerHealthReadyRequiresExactClusterAndSchema(t *testing.T) {
	cluster := model.ID()
	good := healthResponse{Status: "ready", ClusterID: cluster, StateSchema: model.StateSchema}
	if !workerHealthReady(good, cluster) {
		t.Fatal("accepted health response rejected")
	}
	for _, bad := range []healthResponse{
		{Status: "ready", ClusterID: model.ID(), StateSchema: model.StateSchema},
		{Status: "not-ready", ClusterID: cluster, StateSchema: model.StateSchema},
		{Status: "ready", ClusterID: cluster, StateSchema: model.StateSchema + 1},
	} {
		if workerHealthReady(bad, cluster) {
			t.Fatalf("accepted untrusted health response: %#v", bad)
		}
	}
}

func TestReadSetupCredentialRefusesSymlinkAndInvalidPrivateKey(t *testing.T) {
	d := t.TempDir()
	ca := filepath.Join(d, "client.crt")
	key := filepath.Join(d, "client.key")
	if err := os.WriteFile(ca, []byte("ca"), 0600); err != nil {
		t.Fatal(err)
	}
	if err := os.WriteFile(key, []byte("key"), 0600); err != nil {
		t.Fatal(err)
	}
	if got, err := readSetupCredential(ca, 1<<20, false); err != nil || string(got) != "ca" {
		t.Fatalf("valid certificate rejected: %v", err)
	}
	if got, err := readSetupCredential(key, 64<<10, true); err != nil || string(got) != "key" {
		t.Fatalf("valid private key rejected: %v", err)
	}
	link := filepath.Join(d, "client-link.crt")
	if err := os.Symlink(ca, link); err != nil {
		t.Fatal(err)
	}
	if _, err := readSetupCredential(link, 1<<20, false); err == nil {
		t.Fatal("followed certificate symlink")
	}
	parentLink := filepath.Join(d, "parent-link")
	if err := os.Symlink(d, parentLink); err != nil {
		t.Fatal(err)
	}
	if _, err := readSetupCredential(filepath.Join(parentLink, "client.crt"), 1<<20, false); err == nil {
		t.Fatal("followed certificate parent symlink")
	}
	if err := os.Chmod(key, 0640); err != nil {
		t.Fatal(err)
	}
	if _, err := readSetupCredential(key, 64<<10, true); err == nil {
		t.Fatal("accepted private key with group permissions")
	}
	oversized := filepath.Join(d, "oversized.crt")
	if err := os.WriteFile(oversized, []byte("0123456789"), 0600); err != nil {
		t.Fatal(err)
	}
	if _, err := readSetupCredential(oversized, 4, false); err == nil {
		t.Fatal("accepted oversized credential")
	}
}

func TestReadJoinBundleRejectsSymlinkedInput(t *testing.T) {
	d := t.TempDir()
	input := filepath.Join(d, "join.json")
	if err := os.WriteFile(input, []byte("{}\n"), 0600); err != nil {
		t.Fatal(err)
	}
	if _, err := readJoinBundle(input); err != nil {
		t.Fatalf("valid join bundle rejected: %v", err)
	}
	link := filepath.Join(d, "join-link.json")
	if err := os.Symlink(input, link); err != nil {
		t.Fatal(err)
	}
	if _, err := readJoinBundle(link); err == nil {
		t.Fatal("followed join bundle symlink")
	}
	parentLink := filepath.Join(d, "parent-link")
	if err := os.Symlink(d, parentLink); err != nil {
		t.Fatal(err)
	}
	if _, err := readJoinBundle(filepath.Join(parentLink, "join.json")); err == nil {
		t.Fatal("followed join bundle parent symlink")
	}
	if err := os.Chmod(input, 0640); err != nil {
		t.Fatal(err)
	}
	if _, err := readJoinBundle(input); err == nil {
		t.Fatal("accepted join bundle with group permissions")
	}
}

func TestReadJoinBundleRejectsOversizedInput(t *testing.T) {
	d := t.TempDir()
	path := filepath.Join(d, "join.json")
	if err := os.WriteFile(path, bytes.Repeat([]byte("x"), 32769), 0600); err != nil {
		t.Fatal(err)
	}
	if _, err := readJoinBundle(path); err == nil {
		t.Fatal("accepted oversized join bundle")
	}
}

func TestReadJoinBundleAcceptsExactSizeLimit(t *testing.T) {
	d := t.TempDir()
	path := filepath.Join(d, "join.json")
	raw := append([]byte("{}"), bytes.Repeat([]byte(" "), 32766)...)
	if len(raw) != 32768 {
		t.Fatalf("test fixture has unexpected size: %d", len(raw))
	}
	if err := os.WriteFile(path, raw, 0600); err != nil {
		t.Fatal(err)
	}
	if _, err := readJoinBundle(path); err != nil {
		t.Fatalf("rejected exact-size join bundle: %v", err)
	}
}

func TestValidateNewBundleOutput(t *testing.T) {
	d := t.TempDir()
	missing := filepath.Join(d, "new", "join.json")
	if err := validateNewBundleOutput(missing); err != nil {
		t.Fatalf("rejected missing output path: %v", err)
	}

	existing := filepath.Join(d, "existing.json")
	if err := os.WriteFile(existing, []byte("old"), 0600); err != nil {
		t.Fatal(err)
	}
	if err := validateNewBundleOutput(existing); err == nil || err.Error() != "OUTPUT_FILE_ALREADY_EXISTS" {
		t.Fatalf("unexpected existing-file result: %v", err)
	}

	link := filepath.Join(d, "dangling.json")
	if err := os.Symlink(filepath.Join(d, "does-not-exist.json"), link); err != nil {
		t.Fatal(err)
	}
	if err := validateNewBundleOutput(link); err == nil || err.Error() != "OUTPUT_FILE_PATH_UNSAFE" {
		t.Fatalf("did not reject final symlink: %v", err)
	}

	parent := filepath.Join(d, "parent-link")
	if err := os.Symlink(filepath.Join(d, "missing-parent"), parent); err != nil {
		t.Fatal(err)
	}
	if err := validateNewBundleOutput(filepath.Join(parent, "join.json")); err == nil || !strings.HasPrefix(err.Error(), "OUTPUT_FILE_PATH_UNSAFE:") {
		t.Fatalf("did not reject parent symlink: %v", err)
	}

	if err := validateNewBundleOutput("   "); err == nil || err.Error() != "OUTPUT_FILE_PATH_INVALID" {
		t.Fatalf("did not reject empty output path: %v", err)
	}
}


func TestPersistBundleBeforeRegistrationOrdersLocalWriteFirst(t *testing.T) {
	d := t.TempDir()
	out := filepath.Join(d, "join.json")
	called := false
	err := persistBundleBeforeRegistration(out, Bundle{NodeName: "worker-1"}, func() error {
		called = true
		if _, err := os.Stat(out); err != nil {
			return err
		}
		return nil
	})
	if err != nil {
		t.Fatalf("persist/register failed: %v", err)
	}
	if !called {
		t.Fatal("registration callback was not invoked")
	}
	if info, err := os.Stat(out); err != nil || info.Mode().Perm() != 0600 {
		t.Fatalf("bundle was not durably staged with private permissions: %v", err)
	}
}

func TestPersistBundleBeforeRegistrationDoesNotRegisterAfterWriteFailure(t *testing.T) {
	d := t.TempDir()
	parent := filepath.Join(d, "not-a-directory")
	if err := os.WriteFile(parent, []byte("sentinel"), 0600); err != nil {
		t.Fatal(err)
	}
	out := filepath.Join(parent, "join.json")
	called := false
	err := persistBundleBeforeRegistration(out, Bundle{}, func() error {
		called = true
		return nil
	})
	if err == nil {
		t.Fatal("expected local bundle write failure")
	}
	if called {
		t.Fatal("registration callback ran after local write failure")
	}
}

func TestPersistBundleBeforeRegistrationDoesNotReplaceExistingDestination(t *testing.T) {
	d := t.TempDir()
	out := filepath.Join(d, "join.json")
	if err := os.WriteFile(out, []byte("existing"), 0600); err != nil {
		t.Fatal(err)
	}
	called := false
	if err := persistBundleBeforeRegistration(out, Bundle{NodeName: "replacement"}, func() error {
		called = true
		return nil
	}); err == nil {
		t.Fatal("replaced existing bundle destination")
	}
	if called {
		t.Fatal("registration callback ran for existing destination")
	}
	content, err := os.ReadFile(out)
	if err != nil || string(content) != "existing" {
		t.Fatalf("existing destination changed: %q %v", content, err)
	}
}

func TestValidateJoinClientRejectsUntrustedFailoverEndpoint(t *testing.T) {
	b := Bundle{
		Server:    "https://control.example",
		Servers:   []string{"http://attacker.example"},
		ClusterID: model.ID(),
	}
	if err := validateJoinClient(b); err == nil {
		t.Fatal("accepted non-TLS failover endpoint")
	}
}
