package engine

import (
	"context"
	"github.com/JossefMo1/Werftkern_Kubernetes/internal/model"
	"os"
	"path/filepath"
	"strings"
	"testing"
)

func TestSecretsStagedBeforeCreateAndRemovedOnStop(t *testing.T) {
	f := dockerTest(t)
	a := allocation()
	a.Spec.Secrets = []model.SecretRef{{Name: "db", Version: 1}}
	calls := 0
	f.d.Secrets = func(context.Context, model.Allocation) (map[string][]byte, error) {
		calls++
		return map[string][]byte{"db": []byte("secret-value")}, nil
	}
	for i := 0; i < 2; i++ {
		if _, e := f.d.Ensure(context.Background(), a, "127.0.0.1", func() bool { return true }); e != nil {
			t.Fatal(e)
		}
	}
	if calls != 1 || f.creates != 1 {
		t.Fatal("repeated fetch/create")
	}
	h := f.create["HostConfig"].(map[string]any)
	if h["RestartPolicy"].(map[string]any)["Name"] != "no" {
		t.Fatal("daemon could restart before tmpfs secrets are restored")
	}
	bind := h["Binds"].([]any)[0].(string)
	if !strings.HasSuffix(bind, ":/run/secrets:ro,rprivate") {
		t.Fatal(bind)
	}
	path := filepath.Join(f.d.SecretRoot, a.ID, "db")
	b, e := os.ReadFile(path)
	if e != nil || string(b) != "secret-value" {
		t.Fatal(e)
	}
	st, _ := os.Stat(path)
	if st.Mode().Perm() != 0444 {
		t.Fatal("mode")
	}
	if e = f.d.Stop(context.Background(), a.ID); e != nil {
		t.Fatal(e)
	}
	if _, e = os.Stat(path); !os.IsNotExist(e) {
		t.Fatal("secret retained")
	}
}
func TestMissingSecretNeverStartsContainer(t *testing.T) {
	f := dockerTest(t)
	a := allocation()
	a.Spec.Secrets = []model.SecretRef{{Name: "db", Version: 1}}
	if _, e := f.d.Ensure(context.Background(), a, "127.0.0.1", func() bool { return true }); e == nil {
		t.Fatal("missing secret accepted")
	}
	if f.creates != 0 || f.starts != 0 {
		t.Fatal("started without secret")
	}
}
func TestSecretScopeMismatchAndSymlinkRejected(t *testing.T) {
	f := dockerTest(t)
	a := allocation()
	a.Spec.Secrets = []model.SecretRef{{Name: "db", Version: 1}}
	f.d.Secrets = func(context.Context, model.Allocation) (map[string][]byte, error) {
		return map[string][]byte{"foreign": []byte("x")}, nil
	}
	if _, e := f.d.secretDirectory(context.Background(), a); e == nil {
		t.Fatal("foreign set")
	}
	os.Symlink(t.TempDir(), filepath.Join(f.d.SecretRoot, a.ID))
	if _, e := f.d.secretDirectory(context.Background(), a); e == nil {
		t.Fatal("symlink")
	}
}

func TestSecretRootRejectsSymlinkedParent(t *testing.T) {
	f := dockerTest(t)
	a := allocation()
	a.Spec.Secrets = []model.SecretRef{{Name: "db", Version: 1}}
	f.d.Secrets = func(context.Context, model.Allocation) (map[string][]byte, error) {
		return map[string][]byte{"db": []byte("secret-value")}, nil
	}
	parent := t.TempDir()
	target := t.TempDir()
	link := filepath.Join(parent, "redirect")
	if err := os.Symlink(target, link); err != nil {
		t.Fatal(err)
	}
	f.d.SecretRoot = filepath.Join(link, "secrets")
	if _, err := f.d.secretDirectory(context.Background(), a); err == nil {
		t.Fatal("symlinked secret root parent accepted")
	}
	if _, err := os.Stat(filepath.Join(target, "secrets")); !os.IsNotExist(err) {
		t.Fatal("secret root was created through a symlinked parent")
	}
}

func TestSecretManifestReuseRejectsContentDrift(t *testing.T) {
	f := dockerTest(t)
	a := allocation()
	a.Spec.Secrets = []model.SecretRef{{Name: "db", Version: 1}}
	f.d.Secrets = func(context.Context, model.Allocation) (map[string][]byte, error) {
		return map[string][]byte{"db": []byte("secret-value")}, nil
	}
	if _, err := f.d.secretDirectory(context.Background(), a); err != nil {
		t.Fatal(err)
	}
	path := filepath.Join(f.d.SecretRoot, a.ID, "db")
	if err := os.Chmod(path, 0600); err != nil {
		t.Fatal(err)
	}
	if err := os.WriteFile(path, []byte("tampered"), 0600); err != nil {
		t.Fatal(err)
	}
	if err := os.Chmod(path, 0444); err != nil {
		t.Fatal(err)
	}
	if _, err := f.d.secretDirectory(context.Background(), a); err == nil || !strings.Contains(err.Error(), "SECRET_MATERIAL_CONTENT_MISMATCH") {
		t.Fatalf("content drift accepted: %v", err)
	}
}

func TestSecretManifestReuseRejectsSymlink(t *testing.T) {
	f := dockerTest(t)
	a := allocation()
	a.Spec.Secrets = []model.SecretRef{{Name: "db", Version: 1}}
	dir := filepath.Join(f.d.SecretRoot, a.ID)
	if err := os.MkdirAll(dir, 0700); err != nil {
		t.Fatal(err)
	}
	if err := os.WriteFile(filepath.Join(dir, "db"), []byte("secret-value"), 0444); err != nil {
		t.Fatal(err)
	}
	target := filepath.Join(t.TempDir(), "manifest")
	if err := os.WriteFile(target, []byte(model.Hash(a.Spec)), 0400); err != nil {
		t.Fatal(err)
	}
	if err := os.Symlink(target, filepath.Join(dir, ".manifest")); err != nil {
		t.Fatal(err)
	}
	if _, err := f.d.secretDirectory(context.Background(), a); err == nil {
		t.Fatal("symlinked manifest accepted")
	}
}

func TestSecretProductionModeRejectsDiskFilesystem(t *testing.T) {
	f := dockerTest(t)
	f.d.RequireSecretTmpfs = true
	a := allocation()
	a.Spec.Secrets = []model.SecretRef{{Name: "db", Version: 1}}
	if _, e := f.d.secretDirectory(context.Background(), a); e == nil {
		t.Fatal("disk accepted as tmpfs")
	}
}
