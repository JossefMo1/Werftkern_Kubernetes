package engine

import (
	"context"
	"encoding/json"
	"errors"
	"github.com/JossefMo1/Werftkern_Kubernetes/internal/model"
	"net"
	"net/http"
	"net/http/httptest"
	"os"
	"path/filepath"
	"strconv"
	"strings"
	"testing"
)

// dockerFixture implements selected Engine HTTP endpoints, NOT container isolation.
type dockerFixture struct {
	d                               *Docker
	c                               *inspection
	creates, starts, stops, deletes int
	create                          map[string]any
	imageExists, volumes, imageIdentityMismatch bool
	api, min                        string
	containersBody                  string
}

func dockerTest(t *testing.T) *dockerFixture {
	t.Helper()
	f := &dockerFixture{imageExists: true, api: "1.51", min: "1.41"}
	// Unix sockets have a platform-specific short pathname bound.
	dir, e := os.MkdirTemp("", "cpr-engine-")
	if e != nil {
		t.Fatal(e)
	}
	t.Cleanup(func() { os.RemoveAll(dir) })
	socket := filepath.Join(dir, "docker.sock")
	l, e := net.Listen("unix", socket)
	if e != nil {
		t.Fatal(e)
	}
	s := &http.Server{Handler: http.HandlerFunc(f.serve)}
	go s.Serve(l)
	t.Cleanup(func() { s.Close() })
	f.d = NewDocker(socket, strings.Repeat("a", 32))
	f.d.SecretRoot = t.TempDir()
	os.Chmod(f.d.SecretRoot, 0700)
	f.d.RequireSecretTmpfs = false
	return f
}

func TestNewDockerDisablesEnvironmentProxy(t *testing.T) {
	d := NewDocker("/run/docker.sock", strings.Repeat("a", 32))
	transport, ok := d.Client.Transport.(*http.Transport)
	if !ok {
		t.Fatalf("unexpected Docker transport type %T", d.Client.Transport)
	}
	if transport.Proxy != nil {
		t.Fatal("Docker API transport must not honor HTTP(S)_PROXY")
	}
}

func (f *dockerFixture) serve(w http.ResponseWriter, r *http.Request) {
	w.Header().Set("Content-Type", "application/json")
	if r.URL.Path == "/version" {
		json.NewEncoder(w).Encode(map[string]string{"ApiVersion": f.api, "MinAPIVersion": f.min})
		return
	}
	p := strings.TrimPrefix(r.URL.Path, "/v1.51")
	switch {
	case p == "/info":
		w.Write([]byte(`{}`))
	case strings.HasPrefix(p, "/images/") && strings.HasSuffix(p, "/json"):
		if !f.imageExists {
			http.NotFound(w, r)
			return
		}
		v := map[string]any{}
		if f.volumes {
			v["/data"] = map[string]any{}
		}
		image := "sha256:" + strings.Repeat("c", 64)
		if f.imageIdentityMismatch {
			image = "sha256:" + strings.Repeat("d", 64)
		}
		json.NewEncoder(w).Encode(map[string]any{
			"Id": image, "Image": image, "RepoDigests": []string{},
			"Config": map[string]any{"Image": image, "Volumes": v},
		})
	case p == "/containers/create":
		f.creates++
		json.NewDecoder(r.Body).Decode(&f.create)
		f.c = &inspection{}
		b, _ := json.Marshal(f.create)
		json.Unmarshal(b, &f.c.Config)
		w.WriteHeader(201)
		w.Write([]byte(`{"Id":"fixture"}`))
	case strings.HasSuffix(p, "/json") && strings.HasPrefix(p, "/containers/cpr-"):
		if f.c == nil {
			http.NotFound(w, r)
			return
		}
		json.NewEncoder(w).Encode(f.c)
	case strings.HasSuffix(p, "/start"):
		f.starts++
		f.c.State.Running = true
		w.WriteHeader(204)
	case strings.HasSuffix(p, "/stop"):
		f.stops++
		f.c.State.Running = false
		w.WriteHeader(204)
	case r.Method == "DELETE":
		f.deletes++
		f.c = nil
		w.WriteHeader(204)
	case p == "/containers/json":
		if f.containersBody != "" {
			_, _ = w.Write([]byte(f.containersBody))
			return
		}
		if f.c == nil {
			w.Write([]byte(`[]`))
			return
		}
		json.NewEncoder(w).Encode([]any{map[string]any{"Labels": f.c.Config.Labels}})
	default:
		http.NotFound(w, r)
	}
}
func allocation() model.Allocation {
	return model.Allocation{ID: strings.Repeat("b", 32), Spec: model.Spec{Image: "sha256:" + strings.Repeat("c", 64), Replicas: 1, CPUMilli: 500, MemoryMiB: 64}}
}
func TestDockerResponseBoundsRejectOversizeAndAmbiguousStreams(t *testing.T) {
	if _, err := readBounded(strings.NewReader(strings.Repeat("x", 4)), 3); err == nil || err.Error() != "RESPONSE_BODY_LIMIT_EXCEEDED" {
		t.Fatalf("oversized response accepted: %v", err)
	}
	for _, raw := range []string{
		`{"stream":"ok","Stream":"ambiguous"}`,
		`{"error":"pull failed"}`,
		`{"stream":"ok"} trailing`,
	} {
		if err := consumeJSONStream([]byte(raw)); err == nil {
			t.Fatalf("invalid Docker stream accepted: %q", raw)
		}
	}
	valid := `{"stream":"ok"}` + "\n" + `{"stream":"done"}`
	if err := consumeJSONStream([]byte(valid)); err != nil {
		t.Fatalf("valid Docker stream rejected: %v", err)
	}
}

func TestEngineCreatesConstrainedContainerAndReplays(t *testing.T) {
	f := dockerTest(t)
	a := allocation()
	ctx := context.Background()
	for i := 0; i < 2; i++ {
		r, e := f.d.Ensure(ctx, a, "127.0.0.1", func() bool { return true })
		if e != nil || r.Phase != "ready" {
			t.Fatal(r, e)
		}
	}
	if f.creates != 1 || f.starts != 1 {
		t.Fatal("duplicate container", f.creates, f.starts)
	}
	if f.create["User"] != "65532:65532" {
		t.Fatal(f.create)
	}
	h := f.create["HostConfig"].(map[string]any)
	if h["ReadonlyRootfs"] != true || h["Privileged"] != false || h["Memory"].(float64) != 64*1024*1024 || h["CpuQuota"].(float64) != 50000 {
		t.Fatal(h)
	}
	if h["CapDrop"].([]any)[0] != "ALL" || h["SecurityOpt"].([]any)[0] != "no-new-privileges:true" {
		t.Fatal(h)
	}
	if _, ok := h["Binds"]; ok {
		t.Fatal("host bind mounts")
	}
	ids, e := f.d.Owned(ctx)
	if e != nil || len(ids) != 1 || ids[0] != a.ID {
		t.Fatal(ids, e)
	}
	for i := 0; i < 2; i++ {
		if e = f.d.Stop(ctx, a.ID); e != nil {
			t.Fatal(e)
		}
	}
	if f.stops != 1 || f.deletes != 1 {
		t.Fatal("non-idempotent stop")
	}
}
func TestEngineOwnershipConflictNeverMutates(t *testing.T) {
	f := dockerTest(t)
	f.c = &inspection{}
	f.c.Config.Labels = map[string]string{clusterLabel: "foreign"}
	f.c.State.Running = true
	_, e := f.d.Ensure(context.Background(), allocation(), "127.0.0.1", func() bool { return true })
	if e == nil {
		t.Fatal("adopted foreign container")
	}
	if e = f.d.Stop(context.Background(), allocation().ID); e == nil {
		t.Fatal("stopped foreign container")
	}
	ids, _ := f.d.Owned(context.Background())
	if len(ids) != 0 || f.stops+f.starts+f.creates+f.deletes != 0 {
		t.Fatal("mutated foreign resources")
	}
}
func TestEngineDoesNotReplaceChangedSpecInPlace(t *testing.T) {
	f := dockerTest(t)
	a := allocation()
	f.d.Ensure(context.Background(), a, "127.0.0.1", func() bool { return true })
	a.Spec.CPUMilli = 600
	_, e := f.d.Ensure(context.Background(), a, "127.0.0.1", func() bool { return true })
	if e == nil || f.creates != 1 {
		t.Fatal(e)
	}
}
func TestEngineRejectsMissingLocalImageAndDeclaredVolumes(t *testing.T) {
	for _, name := range []string{"missing", "volumes"} {
		t.Run(name, func(t *testing.T) {
			f := dockerTest(t)
			f.imageExists = name != "missing"
			f.volumes = name == "volumes"
			_, e := f.d.Ensure(context.Background(), allocation(), "127.0.0.1", func() bool { return true })
			if e == nil || f.creates != 0 {
				t.Fatal(e)
			}
		})
	}
}

func TestEngineRejectsImageDigestIdentityMismatch(t *testing.T) {
	f := dockerTest(t)
	f.imageIdentityMismatch = true
	_, e := f.d.Ensure(context.Background(), allocation(), "127.0.0.1", func() bool { return true })
	if e == nil || e.Error() != "IMAGE_DIGEST_MISMATCH" || f.creates != 0 {
		t.Fatalf("mismatched image identity was accepted: err=%v creates=%d", e, f.creates)
	}
}

func TestImageIdentityMatchesRegistryDigest(t *testing.T) {
	digest := "sha256:" + strings.Repeat("a", 64)
	requested := "registry.example/app@"+digest
	meta := inspection{RepoDigests: []string{"registry.example/app@" + digest}}
	if !imageIdentityMatches(meta, requested) {
		t.Fatal("matching registry digest rejected")
	}
	meta.RepoDigests = []string{"registry.example/app@sha256:" + strings.Repeat("b", 64)}
	if imageIdentityMatches(meta, requested) {
		t.Fatal("different registry digest accepted")
	}
}
func TestEngineStopsStaleStart(t *testing.T) {
	f := dockerTest(t)
	_, e := f.d.Ensure(context.Background(), allocation(), "127.0.0.1", func() bool { return false })
	if !errors.Is(e, ErrStale) || f.creates != 0 {
		t.Fatal(e)
	}
}
func TestEngineRejectsInvalidAllocationPortAndPublicIP(t *testing.T) {
	f := dockerTest(t)
	a := allocation()
	a.Spec.Port = 8080
	a.Spec.ReadinessPath = "/healthz"
	a.HostPort = 80
	if _, e := f.d.Ensure(context.Background(), a, "127.0.0.1", func() bool { return true }); e == nil {
		t.Fatal("privileged host port accepted")
	}
	a = allocation()
	if _, e := f.d.Ensure(context.Background(), a, "8.8.8.8", func() bool { return true }); e == nil {
		t.Fatal("public node accepted")
	}
}
func TestEngineLoadRejectsSymlinkedArchives(t *testing.T) {
	f := dockerTest(t)
	root := t.TempDir()
	payload := filepath.Join(root, "image.tar")
	if err := os.WriteFile(payload, []byte("image"), 0o600); err != nil {
		t.Fatal(err)
	}
	finalLink := filepath.Join(root, "image-link.tar")
	if err := os.Symlink(payload, finalLink); err != nil {
		t.Fatal(err)
	}
	if err := f.d.Load(context.Background(), finalLink); err == nil {
		t.Fatal("accepted final symlink image archive")
	}

	targetDir := t.TempDir()
	parentLink := filepath.Join(root, "parent-link")
	if err := os.Symlink(targetDir, parentLink); err != nil {
		t.Fatal(err)
	}
	parentPath := filepath.Join(parentLink, "image.tar")
	if err := os.WriteFile(filepath.Join(targetDir, "image.tar"), []byte("image"), 0o600); err != nil {
		t.Fatal(err)
	}
	if err := f.d.Load(context.Background(), parentPath); err == nil {
		t.Fatal("accepted symlinked parent for image archive")
	}
}

func TestEngineNegotiationRejectsIncompatibleAPI(t *testing.T) {
	f := dockerTest(t)
	f.api = "1.60"
	f.min = "1.55"
	if f.d.Health(context.Background()) == nil {
		t.Fatal("unsupported API accepted")
	}
}
func TestEngineRejectsAmbiguousJSONResponses(t *testing.T) {
	f := dockerTest(t)
	for _, body := range []string{"[{\"Labels\":{}}]{}", "[{\"Labels\":{},\"labels\":{}}]"} {
		f.containersBody = body
		if _, err := f.d.Owned(context.Background()); err == nil || err.Error() != "ENGINE_RESPONSE_INVALID" {
			t.Fatalf("ambiguous Docker response accepted: %q err=%v", body, err)
		}
	}
}

func TestAPINumberRequiresCanonicalCompleteVersion(t *testing.T) {
	for _, tc := range []struct {
		value string
		minor int
		ok bool
	}{
		{value: "1.41", minor: 41, ok: true},
		{value: "1.51", minor: 51, ok: true},
		{value: "1.051", ok: false},
		{value: "1.51garbage", ok: false},
		{value: "1.51.1", ok: false},
		{value: "1.", ok: false},
		{value: "2.51", ok: false},
		{value: " 1.51", ok: false},
	} {
		t.Run(tc.value, func(t *testing.T) {
			minor, err := apiNumber(tc.value)
			if tc.ok {
				if err != nil || minor != tc.minor {
					t.Fatalf("minor=%d err=%v", minor, err)
				}
				return
			}
			if err == nil {
				t.Fatalf("accepted malformed Docker API version %q", tc.value)
			}
		})
	}
}

func TestEngineRejectsInvalidClusterIDBeforeAPIRequest(t *testing.T) {
	f := dockerTest(t)
	f.d.ClusterID = "short"
	if e := f.d.Health(context.Background()); e == nil || e.Error() != "CLUSTER_ID_INVALID" {
		t.Fatalf("invalid cluster ID was not rejected: %v", e)
	}
	if f.d.api != "" || f.creates+f.starts+f.stops+f.deletes != 0 {
		t.Fatal("invalid cluster ID reached Docker adapter")
	}
}

func TestEngineRejectsInvalidClusterIDBeforeContainerPathConstruction(t *testing.T) {
	f := dockerTest(t)
	f.d.ClusterID = "short"
	a := allocation()
	if _, e := f.d.Ensure(context.Background(), a, "127.0.0.1", func() bool { return true }); e == nil || e.Error() != "CLUSTER_ID_INVALID" {
		t.Fatalf("invalid cluster ID was not rejected by Ensure: %v", e)
	}
	if e := f.d.Stop(context.Background(), a.ID); e == nil || e.Error() != "CLUSTER_ID_INVALID" {
		t.Fatalf("invalid cluster ID was not rejected by Stop: %v", e)
	}
	if f.creates+f.starts+f.stops+f.deletes != 0 {
		t.Fatal("invalid cluster ID reached Docker adapter")
	}
}

func TestEngineLogsRejectsInvalidAllocationIDBeforeDockerRequest(t *testing.T) {
	f := dockerTest(t)
	for _, id := range []string{"", "short", strings.Repeat("g", 32), strings.Repeat("a", 31)+"/json"} {
		t.Run(id, func(t *testing.T) {
			if _, e := f.d.Logs(context.Background(), id); e == nil || e.Error() != "ALLOCATION_ID_INVALID" {
				t.Fatalf("invalid allocation ID was not rejected: %v", e)
			}
			if f.d.api != "" || f.creates+f.starts+f.stops+f.deletes != 0 {
				t.Fatal("invalid allocation ID reached Docker adapter")
			}
		})
	}
}

func TestEngineReadinessAndPrivatePortBinding(t *testing.T) {
	f := dockerTest(t)
	var listener net.Listener
	var e error
	for p := 22800; p < 23000; p++ {
		listener, e = net.Listen("tcp", net.JoinHostPort("127.0.0.1", strconv.Itoa(p)))
		if e == nil {
			break
		}
	}
	if listener == nil {
		t.Fatal("no probe port available")
	}
	status := 200
	probe := httptest.NewUnstartedServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) { w.WriteHeader(status) }))
	probe.Listener = listener
	probe.Start()
	t.Cleanup(probe.Close)
	a := allocation()
	a.Spec.Port = 8080
	a.Spec.ReadinessPath = "/healthz"
	a.HostPort = listener.Addr().(*net.TCPAddr).Port
	for _, code := range []int{200, 503, 302} {
		status = code
		r, e := f.d.Ensure(context.Background(), a, "127.0.0.1", func() bool { return true })
		if e != nil {
			t.Fatal(e)
		}
		if (r.Phase == "ready") != (code == 200) {
			t.Fatal(code, r)
		}
	}
	h := f.create["HostConfig"].(map[string]any)
	binding := h["PortBindings"].(map[string]any)["8080/tcp"].([]any)[0].(map[string]any)
	if binding["HostIp"] != "127.0.0.1" || binding["HostPort"] != strconv.Itoa(a.HostPort) {
		t.Fatal(binding)
	}
}

func TestPostgresReadinessRejectsNonCanonicalExecIDs(t *testing.T) {
	cluster := strings.Repeat("a", 32)
	allocationID := strings.Repeat("b", 32)
	validID := strings.Repeat("c", 64)
	for _, tc := range []struct {
		name      string
		execID    string
		wantReady bool
	}{
		{name: "valid", execID: validID, wantReady: true},
		{name: "non-hex", execID: strings.Repeat("g", 64), wantReady: false},
		{name: "short", execID: strings.Repeat("c", 63), wantReady: false},
		{name: "long", execID: strings.Repeat("c", 65), wantReady: false},
		{name: "path", execID: "../exec", wantReady: false},
	} {
		t.Run(tc.name, func(t *testing.T) {
			starts := 0
			server := httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
				w.Header().Set("Content-Type", "application/json")
				switch {
				case r.URL.Path == "/version":
					_ = json.NewEncoder(w).Encode(map[string]string{"ApiVersion": "1.51", "MinAPIVersion": "1.41"})
				case r.URL.Path == "/v1.51/containers/cpr-" + cluster[:8] + "-" + allocationID + "/exec":
					_ = json.NewEncoder(w).Encode(map[string]string{"Id": tc.execID})
				case strings.HasSuffix(r.URL.Path, "/start") && strings.HasPrefix(r.URL.Path, "/v1.51/exec/"):
					starts++
					w.WriteHeader(http.StatusNoContent)
				case strings.HasSuffix(r.URL.Path, "/json") && strings.HasPrefix(r.URL.Path, "/v1.51/exec/"):
					_ = json.NewEncoder(w).Encode(map[string]any{"Running": false, "ExitCode": 0})
				default:
					http.NotFound(w, r)
				}
			}))
			d := NewDocker("unused", cluster)
			d.Client = &http.Client{Transport: redirectTransport{server.URL}}
			ready := d.postgresReady(context.Background(), allocationID)
			server.Close()
			if ready != tc.wantReady {
				t.Fatalf("ready=%v, want %v for exec id %q", ready, tc.wantReady, tc.execID)
			}
			if !tc.wantReady && starts != 0 {
				t.Fatalf("malformed exec id reached start endpoint: %d", starts)
			}
		})
	}
}
