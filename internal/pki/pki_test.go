package pki

import (
	"crypto/tls"
	"crypto/x509"
	"net/http"
	"net/http/httptest"
	"os"
	"path/filepath"
	"testing"
	"time"
)

func TestCertificateIdentityAndScope(t *testing.T) {
	ca, e := CA("test", time.Now())
	if e != nil {
		t.Fatal(e)
	}
	p, e := Issue(ca, "node:test", "cluster", nil, false, time.Now())
	if e != nil {
		t.Fatal(e)
	}
	if e = ValidateIdentity(ca.Cert, p, "node:test", "cluster"); e != nil {
		t.Fatal(e)
	}
	if ValidateIdentity(ca.Cert, p, "admin", "cluster") == nil || ValidateIdentity(ca.Cert, p, "node:test", "other") == nil {
		t.Fatal("identity confusion")
	}
	foreign, _ := CA("foreign", time.Now())
	if ValidateIdentity(foreign.Cert, p, "node:test", "cluster") == nil {
		t.Fatal("foreign CA accepted")
	}
	oldCA, _ := CA("historic", time.Now().AddDate(-3, 0, 0))
	p, _ = Issue(oldCA, "admin", "cluster", nil, false, time.Now().AddDate(-2, 0, 0))
	if ValidateIdentity(oldCA.Cert, p, "admin", "cluster") == nil {
		t.Fatal("expired certificate accepted")
	}
}
func TestMutualTLSRequired(t *testing.T) {
	ca, _ := CA("test", time.Now())
	server, _ := Issue(ca, "control", "cluster", []string{"127.0.0.1"}, true, time.Now())
	cfg, _ := Server(ca.Cert, server)
	s := httptest.NewUnstartedServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) { w.Write([]byte("ok")) }))
	s.TLS = cfg
	s.StartTLS()
	defer s.Close()
	roots, _ := Pool(ca.Cert)
	noCert := &http.Client{Transport: &http.Transport{TLSClientConfig: &tls.Config{MinVersion: tls.VersionTLS13, RootCAs: roots}}}
	defer noCert.CloseIdleConnections()
	if r, e := noCert.Get(s.URL); e == nil {
		r.Body.Close()
		t.Fatal("client certificate not required")
	}
	user, _ := Issue(ca, "admin", "cluster", nil, false, time.Now())
	client, _ := Client(ca.Cert, user)
	defer client.CloseIdleConnections()
	r, e := client.Get(s.URL)
	if e != nil {
		t.Fatal(e)
	}
	r.Body.Close()
	if r.TLS.Version != tls.VersionTLS13 {
		t.Fatal("unexpected TLS version")
	}
}

func TestClientDisablesEnvironmentProxy(t *testing.T) {
	ca, err := CA("test", time.Now())
	if err != nil {
		t.Fatal(err)
	}
	user, err := Issue(ca, "admin", "cluster", nil, false, time.Now())
	if err != nil {
		t.Fatal(err)
	}
	client, err := Client(ca.Cert, user)
	if err != nil {
		t.Fatal(err)
	}
	defer client.CloseIdleConnections()
	transport, ok := client.Transport.(*http.Transport)
	if !ok {
		t.Fatalf("unexpected transport type %T", client.Transport)
	}
	if transport.Proxy != nil {
		t.Fatal("control-plane client must ignore ambient HTTP(S)_PROXY settings")
	}
}

func TestServerPinsMutualTLSDefaults(t *testing.T) {
	ca, _ := CA("test", time.Now())
	server, _ := Issue(ca, "control", "cluster", []string{"127.0.0.1"}, true, time.Now())
	cfg, err := Server(ca.Cert, server)
	if err != nil {
		t.Fatal(err)
	}
	if cfg.MinVersion != tls.VersionTLS13 {
		t.Fatalf("TLS minimum downgraded: %v", cfg.MinVersion)
	}
	if cfg.ClientAuth != tls.RequireAndVerifyClientCert {
		t.Fatalf("client authentication is not mandatory: %v", cfg.ClientAuth)
	}
	if !cfg.SessionTicketsDisabled {
		t.Fatal("session tickets must be disabled for the control-plane listener")
	}
}

func TestEtcdPeerCertificateCanServeAndConnect(t *testing.T) {
	ca, _ := CA("test", time.Now())
	p, _ := Issue(ca, "etcd-server", "cluster", []string{"127.0.0.1"}, true, time.Now())
	pair, _ := tls.X509KeyPair(p.Cert, p.Key)
	leaf, _ := x509.ParseCertificate(pair.Certificate[0])
	if len(leaf.ExtKeyUsage) != 2 {
		t.Fatal("peer missing mutual usage")
	}
}
func TestInvalidPEMRejected(t *testing.T) {
	if _, e := Pool([]byte("bad")); e == nil {
		t.Fatal("invalid CA")
	}
	if _, e := Client([]byte("bad"), Pair{}); e == nil {
		t.Fatal("invalid client")
	}
}

func TestClientFilesRejectsUnsafePrivateKeyFiles(t *testing.T) {
	ca, err := CA("test", time.Now())
	if err != nil {
		t.Fatal(err)
	}
	leaf, err := Issue(ca, "admin", "cluster", nil, false, time.Now())
	if err != nil {
		t.Fatal(err)
	}
	dir := t.TempDir()
	caPath := filepath.Join(dir, "ca.crt")
	certPath := filepath.Join(dir, "client.crt")
	keyPath := filepath.Join(dir, "client.key")
	for path, raw := range map[string][]byte{caPath: ca.Cert, certPath: leaf.Cert, keyPath: leaf.Key} {
		if err := os.WriteFile(path, raw, 0600); err != nil {
			t.Fatal(err)
		}
	}
	client, err := ClientFiles(caPath, certPath, keyPath)
	if err != nil {
		t.Fatalf("valid credential files rejected: %v", err)
	}
	client.CloseIdleConnections()

	if err := os.Chmod(keyPath, 0640); err != nil {
		t.Fatal(err)
	}
	if _, err := ClientFiles(caPath, certPath, keyPath); err == nil {
		t.Fatal("group-readable private key accepted")
	}

	if err := os.Chmod(keyPath, 0600); err != nil {
		t.Fatal(err)
	}
	link := filepath.Join(dir, "actual.key")
	if err := os.Rename(keyPath, link); err != nil {
		t.Fatal(err)
	}
	if err := os.Symlink(link, keyPath); err != nil {
		t.Fatal(err)
	}
	if _, err := ClientFiles(caPath, certPath, keyPath); err == nil {
		t.Fatal("symlinked private key accepted")
	}}

func TestClientFilesRejectsWritableCredentialParent(t *testing.T) {
	ca, err := CA("test", time.Now())
	if err != nil {
		t.Fatal(err)
	}
	leaf, err := Issue(ca, "admin", "cluster", nil, false, time.Now())
	if err != nil {
		t.Fatal(err)
	}
	dir := t.TempDir()
	caPath := filepath.Join(dir, "ca.crt")
	certPath := filepath.Join(dir, "client.crt")
	keyPath := filepath.Join(dir, "client.key")
	for path, raw := range map[string][]byte{caPath: ca.Cert, certPath: leaf.Cert, keyPath: leaf.Key} {
		if err := os.WriteFile(path, raw, 0600); err != nil {
			t.Fatal(err)
		}
	}
	if err := os.Chmod(dir, 0770); err != nil {
		t.Fatal(err)
	}
	if _, err := ClientFiles(caPath, certPath, keyPath); err == nil {
		t.Fatal("writable credential parent accepted")
	}
}
func TestCredentialMissingParentReturnsError(t *testing.T) {
	path := filepath.Join(t.TempDir(), "missing", "client.crt")
	if _, err := readCredential(path, false); err == nil {
		t.Fatal("missing credential parent accepted")
	}
}
