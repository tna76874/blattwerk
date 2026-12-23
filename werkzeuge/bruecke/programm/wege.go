package main

import (
	"context"
	"errors"
	"fmt"
	"net"
	"net/http"
	"net/netip"
	"net/url"
	"os"
	"strings"
	"sync"
	"syscall"
	"time"
)

// wege findet den Weg ins Internet: direkt oder über den Proxy, der im System, in der Umgebung oder von Hand gesetzt ist.
type wege struct {
	mu         sync.Mutex
	hand       *url.URL // von Hand gesetzt
	aus        bool     // „proxy aus“
	anmeldung  map[string]*url.Userinfo
	wartet     string
	system     func(*url.URL) (*url.URL, error)
	direkt     *http.Transport
	ueberProxy *http.Transport
}

type zielKey struct{}

var errAnmeldung = errors.New("Proxy verlangt Anmeldung")

func neueWege() *wege {
	g := &wege{anmeldung: map[string]*url.Userinfo{}, system: systemProxy}
	basis := func() *http.Transport {
		return &http.Transport{ForceAttemptHTTP2: true, TLSHandshakeTimeout: 15 * time.Second, ResponseHeaderTimeout: 60 * time.Second, IdleConnTimeout: 30 * time.Second}
	}
	g.direkt = basis()
	// Die Prüfung sitzt direkt am Verbindungsaufbau: So hilft es nicht, einen Namen auf eine interne Adresse zeigen zu lassen.
	g.direkt.DialContext = (&net.Dialer{Timeout: 15 * time.Second, Control: func(_, a string, _ syscall.RawConn) error {
		p, err := netip.ParseAddrPort(a)
		if err != nil || istIntern(p.Addr()) {
			return nein{403, "Adressen im eigenen Netz sind nicht erlaubt"}
		}
		return nil
	}}).DialContext
	g.ueberProxy = basis()
	g.ueberProxy.DialContext = (&net.Dialer{Timeout: 15 * time.Second}).DialContext
	g.ueberProxy.Proxy = func(q *http.Request) (*url.URL, error) {
		p, _ := q.Context().Value(zielKey{}).(*url.URL)
		return p, nil
	}
	g.ueberProxy.OnProxyConnectResponse = func(_ context.Context, _ *url.URL, _ *http.Request, a *http.Response) error {
		if a.StatusCode == http.StatusProxyAuthRequired {
			return errAnmeldung
		}
		if a.StatusCode != 200 {
			return nein{502, fmt.Sprintf("Der Proxy lässt diesen Server nicht zu (Antwort %d)", a.StatusCode)}
		}
		return nil
	}
	return g
}

var netze = func() (l []netip.Prefix) {
	for _, s := range []string{"0.0.0.0/8", "100.64.0.0/10", "192.0.0.0/24", "198.18.0.0/15", "240.0.0.0/4", "64:ff9b::/96", "::/96"} {
		l = append(l, netip.MustParsePrefix(s))
	}
	return
}()

func istIntern(a netip.Addr) bool {
	a = a.Unmap().WithZone("")
	if a.IsPrivate() || a.IsLoopback() || a.IsLinkLocalUnicast() || a.IsMulticast() || a.IsUnspecified() {
		return true
	}
	for _, n := range netze {
		if n.Contains(a) {
			return true
		}
	}
	return false
}

// leseProxy versteht „host:port“, „http://host:port“ und „socks5://host:port“, auch mit name:passwort@.
func leseProxy(t string) (*url.URL, error) {
	if !strings.Contains(t, "://") {
		t = "http://" + t
	}
	u, err := url.Parse(t)
	if err != nil || u.Hostname() == "" || (u.Scheme != "http" && u.Scheme != "https" && u.Scheme != "socks5") {
		return nil, errors.New("Diese Proxy-Adresse verstehe ich nicht. Beispiel: proxy 10.1.1.1:8080")
	}
	return &url.URL{Scheme: u.Scheme, Host: u.Host, User: u.User}, nil
}

func (g *wege) vonHand(t string) error {
	g.mu.Lock()
	defer g.mu.Unlock()
	g.wartet = ""
	if t == "aus" {
		g.hand, g.aus = nil, true
		return nil
	}
	u, err := leseProxy(t)
	if err == nil {
		g.hand, g.aus = u, false
	}
	return err
}

// fuer nennt den Proxy für eine Adresse, nil heißt direkt. Reihenfolge: von Hand, Umgebung (HTTPS_PROXY), System.
func (g *wege) fuer(u *url.URL) *url.URL {
	g.mu.Lock()
	hand, aus := g.hand, g.aus
	g.mu.Unlock()
	if aus {
		return nil
	}
	p := hand
	if p == nil {
		p, _ = http.ProxyFromEnvironment(&http.Request{URL: u})
	}
	if p == nil && !umgebungGesetzt() {
		p, _ = g.system(u)
	}
	if p == nil {
		return nil
	}
	k := *p
	g.mu.Lock()
	if a := g.anmeldung[k.Host]; a != nil {
		k.User = a
	}
	g.mu.Unlock()
	return &k
}

func umgebungGesetzt() bool { return os.Getenv("HTTPS_PROXY")+os.Getenv("https_proxy") != "" }

func (g *wege) beschreibung() string {
	if p := g.fuer(&url.URL{Scheme: "https", Host: "github.com"}); p != nil {
		return "über den Proxy " + p.Host
	}
	return "direkt, kein Proxy eingestellt"
}

func (g *wege) wartetAufAnmeldung() string { g.mu.Lock(); defer g.mu.Unlock(); return g.wartet }
func (g *wege) anmelden(host, name, pass string) {
	g.mu.Lock()
	defer g.mu.Unlock()
	g.anmeldung[host], g.wartet = url.UserPassword(name, pass), ""
	g.ueberProxy.CloseIdleConnections()
}

func (g *wege) hole(q *http.Request) (*http.Response, error) {
	p := g.fuer(q.URL)
	if p == nil {
		return g.direkt.RoundTrip(q)
	}
	// Hinter einem Proxy löst oft nur er selbst Namen auf. Kennt dieser Rechner den Namen doch, darf er nicht ins eigene Netz zeigen.
	ctx, halt := context.WithTimeout(q.Context(), 2*time.Second)
	l, _ := net.DefaultResolver.LookupNetIP(ctx, "ip", q.URL.Hostname())
	halt()
	for _, a := range l {
		if istIntern(a) {
			return nil, nein{403, "Adressen im eigenen Netz sind nicht erlaubt"}
		}
	}
	a, err := g.ueberProxy.RoundTrip(q.WithContext(context.WithValue(q.Context(), zielKey{}, p)))
	if errors.Is(err, errAnmeldung) {
		g.mu.Lock()
		neu := g.wartet == ""
		falsch := p.User != nil
		g.wartet = p.Host
		g.mu.Unlock()
		if neu {
			if falsch {
				fmt.Println("\nDer Proxy hat Name oder Passwort nicht angenommen.")
			}
			fmt.Printf("\nDer Proxy %s verlangt eine Anmeldung.\nBenutzername: ", p.Host)
		}
		return nil, nein{502, "Der Schul-Proxy verlangt eine Anmeldung. Gib Name und Passwort im Fenster der Blattwerk-Brücke ein und versuche es dann noch einmal"}
	}
	return a, err
}
