package main

import (
	"crypto/hmac"
	"crypto/tls"
	"encoding/json"
	"errors"
	"net"
	"net/netip"
	"os"
	"slices"
	"strconv"
	"strings"
	"syscall"
	"time"
)

// leseAdresse versteht „10.1.2.3“ und „10.1.2.3:8766“, aber nur im lokalen Netz.
func leseAdresse(t string) (string, error) {
	t = strings.TrimSpace(t)
	if !strings.Contains(t, ":") {
		t += ":" + strconv.Itoa(raumPort)
	}
	p, err := netip.ParseAddrPort(t)
	if err != nil || !p.Addr().Is4() || !imLan(p.Addr()) || p.Port() < 1024 {
		return "", nein{400, "Das ist keine Adresse im lokalen Netz, zum Beispiel 10.1.12.34"}
	}
	return p.String(), nil
}

// tritteBei verbindet mit einem Raum und liefert den Draht, sobald beide Seiten den Code gezeigt haben.
func tritteBei(adresse, code, name string, schluessel []byte) (*draht, error) {
	a, err := leseAdresse(adresse)
	if err != nil {
		return nil, err
	}
	if code, err = leseCode(code); err != nil {
		return nil, err
	}
	if err := pruefeName(name); err != nil {
		return nil, err
	}
	// Das Zertifikat ist selbst gemacht und sagt nichts aus. Geprüft wird die Gegenseite gleich über den Code.
	c, err := tls.DialWithDialer(&net.Dialer{Timeout: 6 * time.Second}, "tcp4", a, &tls.Config{InsecureSkipVerify: true, MinVersion: tls.VersionTLS13})
	if err != nil {
		var ne net.Error
		switch {
		case errors.Is(err, syscall.ECONNREFUSED):
			return nil, nein{502, "Dort ist kein Raum offen"}
		case errors.As(err, &ne) && ne.Timeout() || errors.Is(err, os.ErrDeadlineExceeded):
			return nil, nein{504, "Der andere PC antwortet nicht. Seid ihr im selben Netz? Vielleicht sperrt dort eine Firewall Port " + strconv.Itoa(raumPort)}
		}
		return nil, nein{502, "Keine Verbindung. Nach mehreren falschen Codes ist eine Minute Pause"}
	}
	d := neuerDraht(c)
	r, err := func() (rahmen, error) {
		n, err := rechneNachweise(c, code)
		if err != nil {
			return rahmen{}, err
		}
		if err := d.schreib(rahmen{Nachweis: n.gast}); err != nil {
			return rahmen{}, err
		}
		r, err := d.lies(maxVorCode, 20*time.Second)
		if err != nil || r.Fehler != "" {
			return r, err
		}
		if !hmac.Equal(r.Nachweis, n.leitung) {
			return r, nein{403, "Der andere PC kennt den Einladungscode nicht. Verbindung getrennt"}
		}
		if err := d.schreib(rahmen{Name: name, Schluessel: schluessel}); err != nil {
			return r, err
		}
		return d.lies(maxZeile, 20*time.Second)
	}()
	if err == nil && r.Fehler != "" {
		err = nein{403, strings.TrimSuffix(r.Fehler, ".")}
	}
	if err == nil && r.Raum == nil {
		err = errors.New("unerwartete Antwort")
	}
	if err != nil {
		d.schliesse()
		if n := (nein{}); errors.As(err, &n) {
			return nil, n
		}
		return nil, nein{502, "Die Verbindung ist abgebrochen"}
	}
	d.raus <- rahmen{Leben: true}
	return d.mitErstem(r), nil
}

// mitErstem legt den schon gelesenen Stand für den Empfänger bereit.
func (d *draht) mitErstem(r rahmen) *draht { d.erster = &r; return d }

type fundort struct {
	Raum    string `json:"raum"`
	Adresse string `json:"adresse"`
}

type anschluss struct {
	Name    string `json:"name"`
	Adresse string `json:"adresse"`
	Netz    string `json:"netz"`
	netz    netip.Prefix
}

// anschluesse nennt die eigenen Netze (IPv4, ohne die Schleife 127.0.0.1).
func anschluesse() (l []anschluss) {
	k, _ := net.Interfaces()
	for _, i := range k {
		if i.Flags&net.FlagUp == 0 || i.Flags&net.FlagLoopback != 0 {
			continue
		}
		as, _ := i.Addrs()
		for _, a := range as {
			if p, err := netip.ParsePrefix(a.String()); err == nil && p.Addr().Is4() && imLan(p.Addr()) {
				l = append(l, anschluss{i.Name, p.Addr().String(), p.Masked().String(), p})
			}
		}
	}
	// Virtuelle Netze (Docker, VirtualBox …) nach hinten
	slices.SortStableFunc(l, func(a, b anschluss) int { return virtuell(a.Name) - virtuell(b.Name) })
	return
}

func virtuell(n string) int {
	n = strings.ToLower(n)
	for _, v := range []string{"docker", "podman", "br-", "veth", "virbr", "vbox", "virtualbox", "vmnet", "vmware", "vethernet", "tun", "tap", "zt"} {
		if strings.HasPrefix(n, v) {
			return 1
		}
	}
	return 0
}

func eigeneAdresse() string {
	if a := anschluesse(); len(a) > 0 {
		return a[0].Adresse
	}
	return "127.0.0.1"
}

// sucheRaeume fragt per Rundruf ins eigene Netz.
func sucheRaeume(port int) []fundort {
	l := []fundort{}
	c, err := net.ListenPacket("udp4", ":0")
	if err != nil {
		return l
	}
	defer c.Close()
	ziele := []netip.Addr{netip.MustParseAddr("127.0.0.1"), netip.MustParseAddr("255.255.255.255")}
	for _, a := range anschluesse() {
		b := a.netz.Addr().As4()
		for i := a.netz.Bits(); i < 32; i++ {
			b[i/8] |= 1 << (7 - i%8)
		}
		ziele = append(ziele, netip.AddrFrom4(b))
	}
	for range 2 {
		for _, z := range ziele {
			c.WriteTo([]byte(rundfrage), net.UDPAddrFromAddrPort(netip.AddrPortFrom(z, uint16(port))))
		}
	}
	c.SetReadDeadline(time.Now().Add(1200 * time.Millisecond))
	b, da := make([]byte, 300), map[string]bool{}
	for len(l) < 20 {
		n, von, err := c.ReadFrom(b)
		if err != nil {
			if errors.Is(err, os.ErrDeadlineExceeded) {
				break
			}
			continue
		}
		var f fund1
		u, ok := von.(*net.UDPAddr)
		if !ok || json.Unmarshal(b[:n], &f) != nil || !gutRaum.MatchString(f.Raum) || f.Port < 1024 || f.Port > 65535 || !imLan(u.AddrPort().Addr()) {
			continue
		}
		a := netip.AddrPortFrom(u.AddrPort().Addr().Unmap(), uint16(f.Port))
		if !da[a.String()] {
			da[a.String()] = true
			l = append(l, fundort{f.Raum, a.String()})
		}
	}
	// Ein Raum auf dem eigenen PC antwortet auch über 127.0.0.1: einmal reicht.
	return slices.DeleteFunc(l, func(f fundort) bool {
		p, ok := strings.CutPrefix(f.Adresse, "127.0.0.1:")
		return ok && slices.ContainsFunc(l, func(x fundort) bool {
			return x != f && x.Raum == f.Raum && strings.HasSuffix(x.Adresse, ":"+p)
		})
	})
}
