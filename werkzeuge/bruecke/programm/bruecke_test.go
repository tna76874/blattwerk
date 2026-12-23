package main

import (
	"context"
	"encoding/base64"
	"encoding/json"
	"io"
	"net"
	"net/http"
	"net/http/httptest"
	"net/netip"
	"net/url"
	"os"
	"os/exec"
	"path/filepath"
	"strings"
	"testing"
	"time"
)

const seite, refs = "https://s.hilberg.eu", "/info/refs?service=git-upload-pack"

func frag(w *bruecke, methode, pfad, von string) *httptest.ResponseRecorder {
	q := httptest.NewRequest(methode, pfad, strings.NewReader(""))
	q.Header.Set("Origin", von)
	r := httptest.NewRecorder()
	w.ServeHTTP(r, q)
	return r
}
func antwort(code int, art, ort, t string) *http.Response {
	return &http.Response{StatusCode: code, Header: http.Header{"Content-Type": {art}, "Location": {ort}}, Body: io.NopCloser(strings.NewReader(t))}
}

func TestPruefe(t *testing.T) {
	for _, h := range []string{"github.com", "gitlab.com", "codeberg.org", "git.schule.example.de"} {
		if _, err := pruefe(dienste["git"], "GET", "https://"+h+"/a/b.git"+refs); err != nil {
			t.Error(h, err)
		}
	}
	for _, a := range []string{"https://127.0.0.1/a" + refs, "https://2130706433/a" + refs, "https://[::1]/a" + refs, "https://localhost/a" + refs, "https://nas.local/a" + refs, "http://github.com/a" + refs, "https://github.com:8443/a" + refs, "https://x:y@github.com/a" + refs, "https://github.com/a/info/refs?service=git-receive-pack", "https://github.com/a"} {
		if _, err := pruefe(dienste["git"], "GET", a); err == nil {
			t.Error("durchgelassen:", a)
		}
	}
	if _, err := pruefe(dienste["git"], "POST", "https://github.com/a/git-receive-pack"); err == nil {
		t.Error("push durchgelassen")
	}
}

func TestIntern(t *testing.T) {
	for a, soll := range map[string]bool{"10.1.2.3": true, "192.168.1.1": true, "169.254.169.254": true, "127.0.0.1": true, "::1": true, "fd00::1": true, "fe80::1": true, "::ffff:192.168.1.1": true, "140.82.121.3": false, "2606:50c0::1": false} {
		if istIntern(netip.MustParseAddr(a)) != soll {
			t.Error(a)
		}
	}
}

func TestWebseiten(t *testing.T) {
	w := neueBruecke(strings.Split(webseiten, ","))
	w.wege.waehle("direkt", "")
	for von, soll := range map[string]int{seite: 200, "http://localhost:5173": 200, "http://127.0.0.1:5173": 200, "http://localhost:8080": 403, "http://localhost:5173.boese.example": 403, "null": 403} {
		if r := frag(w, "GET", "/", von); r.Code != soll {
			t.Error(von, r.Code)
		}
	}
	if w.seiten[0] != seite {
		t.Error("geöffnet wird", w.seiten[0])
	}
}

func TestEnde(t *testing.T) {
	w := neueBruecke([]string{seite})
	for i, f := range []struct {
		methode, von, art string
		code              int
	}{{"POST", "https://boese.example", "application/json", 403}, {"POST", seite, "text/plain", 405}, {"GET", seite, "application/json", 405}, {"POST", seite, "application/json", 200}} {
		q := httptest.NewRequest(f.methode, "/ende", strings.NewReader("{}"))
		q.Header.Set("Origin", f.von)
		q.Header.Set("Content-Type", f.art)
		r := httptest.NewRecorder()
		w.ServeHTTP(r, q)
		if r.Code != f.code || (w.lauf.Err() != nil) != (i == 3) {
			t.Error(f, r.Code, w.lauf.Err())
		}
	}
}

func TestFenster(t *testing.T) {
	if err := zeige(t.Context(), [][]string{{"gibt-es-nicht"}}); err != errKeinFenster {
		t.Error(err)
	}
	if _, err := exec.LookPath("sh"); err != nil {
		t.Skip()
	}
	if err := zeige(t.Context(), [][]string{{"sh", "-c", "exit 1"}}); err != errKeinFenster {
		t.Error("sofort gescheitert zählt nicht", err)
	}
	if err := zeige(t.Context(), [][]string{{"sh", "-c", "exit 1"}, {"sh", "-c", "exit 0"}}); err != nil {
		t.Error(err)
	}
	ctx, halt := context.WithTimeout(t.Context(), 100*time.Millisecond)
	defer halt()
	if err := zeige(ctx, [][]string{{"sh", "-c", "exec sleep 20"}}); err != nil || ctx.Err() == nil {
		t.Error("das Fenster schließt mit der Brücke", err)
	}
}

func TestBruecke(t *testing.T) {
	w, ziele := neueBruecke([]string{seite}), []string{}
	w.wege.waehle("direkt", "")
	w.hole = func(q *http.Request) (*http.Response, error) {
		ziele = append(ziele, q.URL.String())
		switch q.URL.Path {
		case "/alt/info/refs":
			return antwort(301, "", "https://codeberg.org/neu"+refs, ""), nil
		case "/fies/info/refs":
			return antwort(301, "", "https://169.254.169.254/neu"+refs, ""), nil
		case "/html/info/refs":
			return antwort(200, "text/html", "", "<html>"), nil
		}
		return antwort(200, "application/x-git-upload-pack-advertisement", "", "ok"), nil
	}
	if r := frag(w, "GET", "/", seite); r.Code != 200 || r.Header().Get("Access-Control-Allow-Origin") != seite {
		t.Error("nicht bereit", r.Code)
	} else if !strings.Contains(r.Body.String(), `"dienste":["git","netz"]`) {
		t.Error(r.Body)
	}
	if r := frag(w, "GET", "/web/github.com/a"+refs, seite); r.Code != 404 {
		t.Error("unbekannter Dienst", r.Code)
	}
	if r := frag(w, "OPTIONS", "/git/github.com/a/git-upload-pack", seite); r.Code != 204 || r.Header().Get("Access-Control-Allow-Private-Network") != "true" {
		t.Error("Vorabfrage", r.Code)
	}
	for _, von := range []string{"https://boese.example", ""} {
		if r := frag(w, "GET", "/git/github.com/a"+refs, von); r.Code != 403 || len(ziele) != 0 {
			t.Error("fremde Seite", r.Code)
		}
	}
	for pfad, code := range map[string]int{"/github.com/a": 200, "/github.com/alt": 200, "/github.com/fies": 403, "/github.com/html": 502, "/192.168.1.1/a": 403} {
		if r := frag(w, "GET", "/git"+pfad+refs, seite); r.Code != code {
			t.Error(pfad, r.Code, r.Body)
		}
	}
	for _, z := range ziele {
		if strings.Contains(z, "169.254") {
			t.Error("interne Umleitung verfolgt")
		}
	}
}

func TestDirektNieInsEigeneNetz(t *testing.T) {
	s := httptest.NewServer(http.HandlerFunc(func(http.ResponseWriter, *http.Request) { t.Error("erreicht") }))
	defer s.Close()
	g := neueWege()
	g.waehle("direkt", "")
	q, _ := http.NewRequest("GET", s.URL, nil)
	if _, err := g.hole(q); err == nil {
		t.Error("eigenes Netz erreicht")
	}
}

// Ein Schul-Proxy mit Anmeldung: erst abgelehnt, nach Eingabe im Fenster zugelassen.
func TestProxyMitAnmeldung(t *testing.T) {
	git := httptest.NewTLSServer(http.HandlerFunc(func(w http.ResponseWriter, _ *http.Request) {
		w.Header().Set("Content-Type", "application/x-git-upload-pack-advertisement")
		io.WriteString(w, "durch den Proxy")
	}))
	defer git.Close()
	n, versuche := 0, 0
	proxy := httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, q *http.Request) {
		if q.Method != "CONNECT" || q.Host != "git.gibtsnicht.example:443" {
			t.Error("unerwartet:", q.Method, q.Host)
		}
		if q.Header.Get("Proxy-Authorization") != "Basic "+base64.StdEncoding.EncodeToString([]byte("mia:geh:eim")) {
			if q.Header.Get("Proxy-Authorization") != "" {
				versuche++
			}
			w.Header().Set("Proxy-Authenticate", "Basic")
			w.WriteHeader(407)
			return
		}
		n++
		z, err := net.Dial("tcp", git.Listener.Addr().String())
		if err != nil {
			t.Error(err)
			return
		}
		c, _, _ := w.(http.Hijacker).Hijack()
		io.WriteString(c, "HTTP/1.1 200 OK\r\n\r\n")
		go func() { io.Copy(z, c); z.Close() }()
		io.Copy(c, z)
		c.Close()
	}))
	defer proxy.Close()
	w := neueBruecke([]string{seite})
	w.wege.ueberProxy.TLSClientConfig = git.Client().Transport.(*http.Transport).TLSClientConfig.Clone()
	w.wege.ueberProxy.TLSClientConfig.ServerName = "example.com"
	p, _ := url.Parse(proxy.URL)
	w.wege.system = func(*url.URL) (*url.URL, error) { return p, nil }
	t.Setenv("HTTPS_PROXY", "")
	t.Setenv("https_proxy", "")
	pfad := "/git/git.gibtsnicht.example/a" + refs
	if r := frag(w, "GET", pfad, seite); r.Code != 502 || !strings.Contains(r.Body.String(), "Anmeldung") {
		t.Fatal(r.Code, r.Body)
	}
	setz := func(j string) zustand {
		q := httptest.NewRequest("POST", "/", strings.NewReader(j))
		q.Header.Set("Origin", seite)
		q.Header.Set("Content-Type", "application/json")
		r := httptest.NewRecorder()
		w.ServeHTTP(r, q)
		var z zustand
		if r.Code != 200 || json.Unmarshal(r.Body.Bytes(), &z) != nil {
			t.Error(j, r.Code, r.Body)
		}
		return z
	}
	if z := w.wege.zustand(); z.Anmeldung != p.Host || z.Falsch || z.Proxy != p.Host {
		t.Errorf("%+v", z)
	}
	setz(`{"name":"mia","passwort":"falsch"}`)
	if frag(w, "GET", pfad, seite); !w.wege.zustand().Falsch {
		t.Error("falsches Passwort nicht gemeldet")
	}
	falsche := versuche
	if frag(w, "GET", pfad, seite); versuche != falsche || !w.wege.zustand().Falsch {
		t.Error("falsches Passwort noch einmal gesendet")
	}
	if z := setz(`{"name":"mia","passwort":"geh:eim"}`); z.Anmeldung != "" || !z.Angemeldet {
		t.Errorf("%+v", z)
	}
	if r := frag(w, "GET", pfad, seite); r.Code != 200 || r.Body.String() != "durch den Proxy" || n != 1 {
		t.Fatal(r.Code, r.Body, n)
	}
	// Einstellungen überleben einen Neustart, das Passwort nicht.
	w.wege.datei = filepath.Join(t.TempDir(), "x", "e.json")
	if z := setz(`{"art":"hand","adresse":"mia:geheim@10.1.1.1:8080"}`); z.Adresse != "10.1.1.1:8080" || z.Proxy != "10.1.1.1:8080" || !z.Angemeldet {
		t.Errorf("%+v", z)
	}
	if b, _ := os.ReadFile(w.wege.datei); strings.Contains(string(b), "geheim") || !strings.Contains(string(b), "10.1.1.1:8080") {
		t.Error("gespeichert:", string(b))
	}
	neu := neueWege()
	neu.datei = w.wege.datei
	neu.lade()
	if z := neu.zustand(); z.Art != "hand" || z.Adresse != "10.1.1.1:8080" || z.Angemeldet {
		t.Errorf("%+v", z)
	}
	if z := setz(`{"art":"direkt"}`); z.Proxy != "" {
		t.Errorf("%+v", z)
	}
	for _, von := range []string{"https://boese.example", ""} {
		q := httptest.NewRequest("POST", "/", strings.NewReader(`{"art":"auto"}`))
		q.Header.Set("Origin", von)
		q.Header.Set("Content-Type", "application/json")
		r := httptest.NewRecorder()
		if w.ServeHTTP(r, q); r.Code != 403 || w.wege.zustand().Art != "direkt" {
			t.Error("fremde Seite darf einstellen", von)
		}
	}
}

func TestSystemangaben(t *testing.T) {
	kein := func(string) string { t.Error("Skript unnötig geholt"); return "" }
	name := func(u *url.URL) string {
		if u == nil {
			return ""
		}
		return u.String()
	}
	mac := "<dictionary> {\n  ExceptionsList : <array> {\n    0 : *.local\n    1 : schule.de\n  }\n  HTTPSEnable : 1\n  HTTPSPort : 3128\n  HTTPSProxy : proxy.schule.de\n}\n"
	if a := name(ausScutil(mac, "github.com", kein)); a != "http://proxy.schule.de:3128" {
		t.Error(a)
	}
	if a := name(ausScutil(mac, "git.schule.de", kein)); a != "" {
		t.Error(a)
	}
	pac := func(a string) string {
		if a != "http://wpad/p.pac" {
			t.Error(a)
		}
		return "function FindProxyForURL(u,h){\n// PROXY alt:1\nif(isPlainHostName(h)) return 'DIRECT'; return 'PROXY 10.0.0.1:8080; DIRECT'; }"
	}
	if a := name(ausScutil("  ProxyAutoConfigEnable : 1\n  ProxyAutoConfigURLString : http://wpad/p.pac\n", "github.com", pac)); a != "http://10.0.0.1:8080" {
		t.Error(a)
	}
	gn := "org.gnome.system.proxy autoconfig-url 'http://wpad/p.pac'\norg.gnome.system.proxy ignore-hosts ['localhost', '*.schule.de']\norg.gnome.system.proxy mode 'MODUS'\norg.gnome.system.proxy.https host 'px'\norg.gnome.system.proxy.https port 3128\n"
	for modus, soll := range map[string]string{"none": "", "manual": "http://px:3128", "auto": "http://10.0.0.1:8080"} {
		if a := name(ausGnome(strings.Replace(gn, "MODUS", modus, 1), "github.com", pac)); a != soll {
			t.Error(modus, a)
		}
	}
	if a := name(ausGnome(strings.Replace(gn, "MODUS", "manual", 1), "git.schule.de", kein)); a != "" {
		t.Error(a)
	}
}

// Kein Proxy eingetragen, direkt gesperrt: Die Brücke findet das Hilfsprogramm auf diesem Computer.
func TestSuche(t *testing.T) {
	t.Setenv("HTTPS_PROXY", "")
	t.Setenv("https_proxy", "")
	adresse := func(f http.HandlerFunc) string {
		s := httptest.NewServer(f)
		t.Cleanup(s.Close)
		return s.Listener.Addr().String()
	}
	web := adresse(func(w http.ResponseWriter, _ *http.Request) { w.WriteHeader(404) })
	px := adresse(func(w http.ResponseWriter, q *http.Request) {
		if q.Method != "CONNECT" {
			t.Error(q.Method)
		}
		w.Header().Set("Proxy-Authenticate", "Basic")
		w.WriteHeader(407)
	})
	l, _ := net.Listen("tcp", "127.0.0.1:0")
	zu := l.Addr().String()
	l.Close()
	alt := []any{lokal, imNetz, proben, wpadURL}
	defer func() {
		lokal, imNetz, proben, wpadURL = alt[0].([]string), alt[1].([]string), alt[2].([]string), alt[3].(string)
	}()
	imNetz, proben, wpadURL = nil, []string{zu}, "http://"+zu+"/"
	neu := func() *wege {
		g := neueWege()
		g.system = func(*url.URL) (*url.URL, error) { return nil, nil }
		return g
	}
	lokal = []string{zu, web, px}
	if z := neu().zustand(); z.Proxy != px || !z.Gefunden || z.Gesperrt {
		t.Errorf("%+v", z)
	}
	lokal = []string{zu, web}
	if z := neu().zustand(); z.Proxy != "" || !z.Gesperrt {
		t.Errorf("%+v", z)
	}
	proben, lokal = []string{web}, []string{px}
	if z := neu().zustand(); z.Proxy != "" || z.Gesperrt {
		t.Errorf("direkt geht vor: %+v", z)
	}
	g := neu()
	g.system = func(*url.URL) (*url.URL, error) { return proxyVon("schule", "3128"), nil }
	g.suche = func() fund { t.Error("Suche trotz Systemeinstellung"); return fund{} }
	if z := g.zustand(); z.Proxy != "schule:3128" || z.Gefunden {
		t.Errorf("%+v", z)
	}
}
