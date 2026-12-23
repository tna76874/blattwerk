package main

import (
	"crypto/ecdh"
	"crypto/hmac"
	"crypto/tls"
	"encoding/json"
	"errors"
	"fmt"
	"net"
	"net/netip"
	"slices"
	"strconv"
	"sync"
	"time"
)

// leitung ist der offene Raum auf dem PC der Raumleitung. Alle Nachrichten laufen hier durch.
type leitung struct {
	mu        sync.Mutex
	code      string
	raum      string
	teile     []*teil // teile[0] ist die Leitung selbst
	topologie string
	pause     bool
	ende      bool
	gesperrt  map[netip.Addr]bool // entfernt, solange der Raum offen ist
	fehl      map[netip.Addr]fehlversuch
	verlauf   []nachricht // nur für die Leitung
	nr        int64
	zuhoerer  net.Listener
	rundruf   net.PacketConn
	offen     int // Verbindungen, die den Code noch nicht gezeigt haben
	rechnet   chan struct{}
	zu        chan struct{}
	einm      sync.Once
}

type fehlversuch struct {
	zahl int
	bis  time.Time
}

type teil struct {
	mitglied
	zu      func(rahmen)
	trenne  func()
	guthab  float64
	zuletzt time.Time
}

var topologien = []string{"stern", "ring", "linie", "masche"}

func oeffneRaum(raum, name string, port int, schluessel []byte, zu func(rahmen)) (*leitung, error) {
	if !gutRaum.MatchString(raum) {
		return nil, nein{400, "Der Raum braucht einen Namen mit höchstens 30 Zeichen"}
	}
	if err := pruefeName(name); err != nil {
		return nil, err
	}
	z, err := frischesZertifikat()
	if err != nil {
		return nil, err
	}
	l, err := net.Listen("tcp4", ":"+strconv.Itoa(port))
	if err != nil {
		return nil, nein{409, fmt.Sprintf("Port %d ist auf diesem PC schon belegt", port)}
	}
	r := &leitung{code: neuerCode(), raum: raum, topologie: "stern", gesperrt: map[netip.Addr]bool{}, fehl: map[netip.Addr]fehlversuch{}, zuhoerer: l, rechnet: make(chan struct{}, 4), zu: make(chan struct{}), nr: time.Now().UnixMilli()}
	r.teile = []*teil{{mitglied: mitglied{Name: name, Adresse: eigeneAdresse(), Schluessel: schluessel}, zu: zu, trenne: func() {}}}
	if r.rundruf, err = net.ListenPacket("udp4", ":"+strconv.Itoa(port)); err == nil {
		go r.antworteRundruf(port)
	}
	go r.nimmAn(&tls.Config{Certificates: []tls.Certificate{z}, MinVersion: tls.VersionTLS13, SessionTicketsDisabled: true})
	go func() {
		select {
		case <-time.After(raumDauer):
			r.schliesse()
		case <-r.zu:
		}
	}()
	r.mu.Lock()
	r.verteileStand()
	r.mu.Unlock()
	return r, nil
}

func (l *leitung) schliesse() {
	l.einm.Do(func() {
		close(l.zu)
		l.zuhoerer.Close()
		if l.rundruf != nil {
			l.rundruf.Close()
		}
		l.mu.Lock()
		defer l.mu.Unlock()
		for _, t := range l.teile {
			t.zu(rahmen{Fehler: "Der Raum ist geschlossen.", Schluss: true})
		}
		l.teile, l.verlauf = nil, nil
	})
}

// Rundruf: „Gibt es hier einen Raum?“ Die Antwort nennt nur Namen und Port, nie den Code.
const rundfrage = "blattwerk-klassennetz?1"

type fund1 struct {
	Raum string `json:"raum"`
	Port int    `json:"port"`
}

func (l *leitung) antworteRundruf(port int) {
	b := make([]byte, 100)
	a, _ := json.Marshal(fund1{l.raum, port})
	var zuletzt time.Time
	zahl := 0
	for {
		n, von, err := l.rundruf.ReadFrom(b)
		if err != nil {
			select {
			case <-l.zu:
				return
			default:
				time.Sleep(50 * time.Millisecond) // Windows meldet hier auch fremde Fehler
				continue
			}
		}
		if time.Since(zuletzt) > time.Second {
			zuletzt, zahl = time.Now(), 0
		}
		if zahl++; zahl > 50 || string(b[:n]) != rundfrage {
			continue
		}
		if u, ok := von.(*net.UDPAddr); ok && imLan(u.AddrPort().Addr()) {
			l.rundruf.WriteTo(a, von)
		}
	}
}

func (l *leitung) nimmAn(k *tls.Config) {
	for {
		c, err := l.zuhoerer.Accept()
		if err != nil {
			select {
			case <-l.zu:
				return
			default:
				time.Sleep(50 * time.Millisecond)
				continue
			}
		}
		p, err := netip.ParseAddrPort(c.RemoteAddr().String())
		if err != nil || !l.einlass(p.Addr().Unmap()) {
			c.Close()
			continue
		}
		go l.empfange(tls.Server(c, k), p.Addr().Unmap())
	}
}

func (l *leitung) einlass(a netip.Addr) bool {
	l.mu.Lock()
	defer l.mu.Unlock()
	f := l.fehl[a]
	if !imLan(a) || l.gesperrt[a] || f.zahl >= 5 && time.Now().Before(f.bis) || l.offen >= 60 {
		return false
	}
	if f.zahl >= 5 {
		delete(l.fehl, a)
	}
	l.offen++
	return true
}

func (l *leitung) empfange(c *tls.Conn, a netip.Addr) {
	d := neuerDraht(c)
	defer d.schliesse()
	t, err := l.begruesse(c, d, a)
	l.mu.Lock()
	l.offen--
	l.mu.Unlock()
	if err != nil {
		var n nein
		if errors.As(err, &n) {
			d.schreib(rahmen{Fehler: n.text, Schluss: true})
		}
		return
	}
	go d.schreibe()
	for {
		r, err := d.lies(maxZeile, lebenszeit)
		if err != nil {
			break
		}
		l.von(t, r)
	}
	l.mu.Lock()
	defer l.mu.Unlock()
	if i := slices.Index(l.teile, t); i > 0 {
		l.teile = slices.Delete(l.teile, i, i+1)
		l.verteileStand()
	}
}

func (l *leitung) begruesse(c *tls.Conn, d *draht, a netip.Addr) (*teil, error) {
	c.SetDeadline(time.Now().Add(8 * time.Second))
	if err := c.Handshake(); err != nil {
		return nil, err
	}
	r, err := d.lies(maxVorCode, 20*time.Second)
	if err != nil {
		return nil, err
	}
	l.rechnet <- struct{}{} // höchstens vier Prüfungen gleichzeitig, sie kosten absichtlich Rechenzeit
	n, err := rechneNachweise(c, l.code)
	<-l.rechnet
	if err != nil {
		return nil, err
	}
	if !hmac.Equal(r.Nachweis, n.gast) {
		l.mu.Lock()
		l.fehl[a] = fehlversuch{l.fehl[a].zahl + 1, time.Now().Add(time.Minute)}
		l.mu.Unlock()
		return nil, nein{403, "Der Einladungscode stimmt nicht."}
	}
	if err := d.schreib(rahmen{Nachweis: n.leitung}); err != nil {
		return nil, err
	}
	if r, err = d.lies(maxVorCode, 20*time.Second); err != nil {
		return nil, err
	}
	if err := pruefeName(r.Name); err != nil {
		return nil, err
	}
	if _, err := ecdh.X25519().NewPublicKey(r.Schluessel); err != nil {
		return nil, nein{400, "Der Schlüssel ist unlesbar."}
	}
	l.mu.Lock()
	defer l.mu.Unlock()
	if slices.ContainsFunc(l.teile, func(t *teil) bool { return t.Name == r.Name }) {
		return nil, nein{409, "Den Namen „" + r.Name + "“ gibt es hier schon. Nimm einen anderen."}
	}
	if len(l.teile) == 0 || len(l.teile) >= hoechstens || l.gesperrt[a] {
		return nil, nein{403, "Der Raum ist voll oder geschlossen."}
	}
	delete(l.fehl, a)
	t := &teil{mitglied: mitglied{Name: r.Name, Adresse: a.String(), Schluessel: r.Schluessel}, zu: d.sende, trenne: d.schliesse}
	l.teile = append(l.teile, t)
	l.verteileStand()
	return t, nil
}

// kanten: Wer ist in der gewählten Topologie mit wem verbunden?
func kanten(art string, n int) (k [][2]int) {
	for i := 1; i < n; i++ {
		if art == "stern" {
			k = append(k, [2]int{0, i})
		} else {
			k = append(k, [2]int{i - 1, i})
		}
	}
	if (art == "ring" || art == "masche") && n > 2 {
		k = append(k, [2]int{n - 1, 0})
	}
	if art == "masche" && n > 3 {
		for i := range n {
			if j := (i + 2) % n; n > 4 || i < 2 {
				k = append(k, [2]int{i, j})
			}
		}
	}
	return
}

// weg sucht den kürzesten Weg über Mitglieder, die nicht ausgefallen sind. nil heißt: nicht erreichbar.
func (l *leitung) weg(von, an *teil) []string {
	if von.Aus || an.Aus {
		return nil
	}
	nachbarn := map[*teil][]*teil{}
	for _, k := range kanten(l.topologie, len(l.teile)) {
		a, b := l.teile[k[0]], l.teile[k[1]]
		if !a.Aus && !b.Aus {
			nachbarn[a], nachbarn[b] = append(nachbarn[a], b), append(nachbarn[b], a)
		}
	}
	vor, reihe := map[*teil]*teil{von: von}, []*teil{von}
	for len(reihe) > 0 && vor[an] == nil {
		t := reihe[0]
		reihe = reihe[1:]
		for _, n := range nachbarn[t] {
			if vor[n] == nil {
				vor[n], reihe = t, append(reihe, n)
			}
		}
	}
	if vor[an] == nil {
		return nil
	}
	w := []string{an.Name}
	for t := an; t != von; t = vor[t] {
		w = append(w, vor[t].Name)
	}
	slices.Reverse(w)
	return w
}

// verteileStand braucht l.mu.
func (l *leitung) verteileStand() {
	if len(l.teile) == 0 {
		return
	}
	s := &raumstand{Raum: l.raum, Leitung: l.teile[0].Name, Topologie: l.topologie, Pause: l.pause, Ende: l.ende}
	for _, t := range l.teile {
		s.Mitglieder = append(s.Mitglieder, t.mitglied)
	}
	for _, k := range kanten(l.topologie, len(l.teile)) {
		s.Kanten = append(s.Kanten, [2]string{l.teile[k[0]].Name, l.teile[k[1]].Name})
	}
	for _, t := range l.teile {
		t.zu(rahmen{Raum: s})
	}
}

func (l *leitung) finde(name string) *teil {
	if i := slices.IndexFunc(l.teile, func(t *teil) bool { return t.Name == name }); i >= 0 {
		return l.teile[i]
	}
	return nil
}

// darf bremst: 30 Rahmen auf einmal, danach 10 je Sekunde.
func (t *teil) darf() bool {
	j := time.Now()
	if t.zuletzt.IsZero() {
		t.guthab = 30
	} else {
		t.guthab = min(30, t.guthab+10*j.Sub(t.zuletzt).Seconds())
	}
	t.zuletzt = j
	if t.guthab < 1 {
		return false
	}
	t.guthab--
	return true
}

// von verarbeitet, was ein Mitglied schickt. Der Absender steht fest, niemand kann sich als jemand anderes ausgeben.
func (l *leitung) von(t *teil, r rahmen) {
	l.mu.Lock()
	defer l.mu.Unlock()
	if r.Leben || !slices.Contains(l.teile, t) || r.N == nil && r.P == nil {
		return
	}
	if r.P != nil && r.P.Antwort {
		if z := l.finde(r.P.An); z != nil {
			z.zu(rahmen{P: &probe{ID: r.P.ID, Von: t.Name, An: z.Name, Antwort: true, Weg: r.P.Weg[:min(len(r.P.Weg), hoechstens)]}})
		}
		return
	}
	if !t.darf() {
		t.zu(rahmen{Fehler: "Langsam, das waren zu viele Nachrichten auf einmal."})
		return
	}
	if p := r.P; p != nil {
		a := &probe{ID: p.ID, Von: p.An, An: t.Name, Antwort: true}
		z := l.finde(p.An)
		if z == nil {
			a.Fehler = "unbekannt"
		} else if a.Weg = l.weg(t, z); a.Weg == nil {
			a.Fehler = "kein Weg"
		} else {
			z.zu(rahmen{P: &probe{ID: p.ID, Von: t.Name, An: z.Name, Weg: a.Weg}})
			return
		}
		t.zu(rahmen{P: a})
		return
	}
	n := *r.N
	n.Von, n.Zeit, n.Weg, n.Verpasst = t.Name, time.Now().UnixMilli(), nil, nil
	if err := pruefeNachricht(&n, l.ende); err != nil {
		t.zu(rahmen{Fehler: err.Error() + "."})
		return
	}
	if l.pause && t != l.teile[0] {
		t.zu(rahmen{Fehler: "Pause: Gerade kann nur die Raumleitung senden."})
		return
	}
	ziele := l.teile
	if n.An != "alle" {
		z := l.finde(n.An)
		if z == nil {
			t.zu(rahmen{Fehler: "„" + n.An[:min(len(n.An), 40)] + "“ ist nicht im Raum."})
			return
		}
		if n.Weg = l.weg(t, z); n.Weg == nil {
			t.zu(rahmen{Fehler: "Kein Weg zu " + z.Name + ": Unterwegs ist ein Gerät ausgefallen."})
			return
		}
		ziele = []*teil{z}
	} else if t.Aus {
		t.zu(rahmen{Fehler: "Dein Gerät ist gerade „ausgefallen“."})
		return
	}
	var gut []*teil
	for _, z := range ziele {
		if z == t && n.An == "alle" {
			continue
		}
		if n.An == "alle" && l.weg(t, z) == nil {
			n.Verpasst = append(n.Verpasst, z.Name)
			continue
		}
		gut = append(gut, z)
	}
	for _, z := range gut {
		if z != t {
			k := n
			if n.Geheim != nil {
				k.Geheim = map[string][]byte{z.Name: n.Geheim[z.Name]}
			}
			z.zu(rahmen{N: &k})
		}
	}
	e := n
	t.zu(rahmen{N: &e}) // Bestätigung mit Weg für den Absender
	l.nr++
	n.Nr = l.nr
	if l.verlauf = append(l.verlauf, n); len(l.verlauf) > 600 {
		l.verlauf = slices.Clone(l.verlauf[100:])
	}
}

func (l *leitung) vonLeitung(r rahmen) {
	l.mu.Lock()
	var t *teil
	if len(l.teile) > 0 {
		t = l.teile[0]
	}
	l.mu.Unlock()
	if t != nil {
		l.von(t, r)
	}
}

type anweisung struct {
	Aktion, Name, Wert string
	An                 bool
}

func (l *leitung) tu(a anweisung) error {
	l.mu.Lock()
	defer l.mu.Unlock()
	t := l.finde(a.Name)
	switch a.Aktion {
	case "pause":
		l.pause = a.An
	case "ende":
		l.ende = a.An
	case "topologie":
		if !slices.Contains(topologien, a.Wert) {
			return nein{400, "Diese Topologie kenne ich nicht"}
		}
		l.topologie = a.Wert
	case "ausfall":
		if t == nil {
			return nein{404, "Dieses Gerät ist nicht mehr da"}
		}
		t.Aus = a.An
	case "entferne":
		if t == nil || t == l.teile[0] {
			return nein{404, "Dieses Gerät lässt sich nicht entfernen"}
		}
		if p, err := netip.ParseAddr(t.Adresse); err == nil && !p.IsLoopback() {
			l.gesperrt[p] = true
		}
		t.zu(rahmen{Fehler: "Die Raumleitung hat dich aus dem Raum genommen.", Schluss: true})
		l.teile = slices.DeleteFunc(l.teile, func(x *teil) bool { return x == t })
	case "einlassen":
		clear(l.gesperrt)
	default:
		return nein{400, "Das kenne ich nicht"}
	}
	l.verteileStand()
	return nil
}

func (l *leitung) protokoll(ab int64) []nachricht {
	l.mu.Lock()
	defer l.mu.Unlock()
	i := slices.IndexFunc(l.verlauf, func(n nachricht) bool { return n.Nr > ab })
	if i < 0 {
		return []nachricht{}
	}
	return slices.Clone(l.verlauf[i:])
}
