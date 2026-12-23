package main

import (
	"context"
	"crypto/tls"
	"encoding/json"
	"fmt"
	"net"
	"net/http/httptest"
	"slices"
	"strings"
	"testing"
	"time"
)

func freierPort(t *testing.T) int {
	l, err := net.Listen("tcp4", "127.0.0.1:0")
	if err != nil {
		t.Fatal(err)
	}
	defer l.Close()
	return l.Addr().(*net.TCPAddr).Port
}

type runde struct {
	t    *testing.T
	port int
	chef *netz
	code string
}

func neueRunde(t *testing.T) runde {
	r := runde{t: t, port: freierPort(t)}
	r.chef = r.netz()
	if err := r.chef.oeffne("Raum 104", "chef"); err != nil {
		t.Fatal(err)
	}
	r.code = r.chef.zustand(0).Code
	return r
}

func (r runde) netz() *netz {
	n := neuesNetz(r.t.Context())
	n.port = r.port
	r.t.Cleanup(n.verlasse)
	return n
}

func (r runde) adresse() string { return fmt.Sprintf("127.0.0.1:%d", r.port) }

func (r runde) gast(name string) *netz {
	r.t.Helper()
	n := r.netz()
	if err := n.trittBei(r.adresse(), r.code, name); err != nil {
		r.t.Fatal(err)
	}
	warte(r.t, name+" ist da", func() bool {
		s := r.chef.zustand(0).Raum
		return slices.ContainsFunc(s.Mitglieder, func(m mitglied) bool { return m.Name == name })
	})
	return n
}

func warte(t *testing.T, was string, f func() bool) {
	t.Helper()
	for range 300 {
		if f() {
			return
		}
		time.Sleep(10 * time.Millisecond)
	}
	t.Fatal("kam nicht: " + was)
}

func letzte(n *netz) ereignis {
	p := n.zustand(0).Post
	if len(p) == 0 {
		return ereignis{}
	}
	return p[len(p)-1]
}

func hatNachricht(n *netz, inhalt string) bool {
	e := letzte(n)
	return e.N != nil && e.N.Inhalt == inhalt
}

func TestNachrichten(t *testing.T) {
	r := neueRunde(t)
	anna, ben := r.gast("anna"), r.gast("ben")
	if err := anna.sendeNachricht("ben", "mail", "Hallo Ben"); err != nil {
		t.Fatal(err)
	}
	warte(t, "Brief", func() bool { return hatNachricht(ben, "Hallo Ben") && hatNachricht(anna, "Hallo Ben") })
	e := letzte(ben).N
	if e.Von != "anna" || !slices.Equal(e.Weg, []string{"anna", "chef", "ben"}) {
		t.Error(e)
	}
	if len(r.chef.zustand(0).Post) != 0 || len(r.chef.raum.protokoll(0)) != 1 {
		t.Error("Die Leitung sieht Fremdes nur im Protokoll")
	}
	if err := r.chef.sendeNachricht("alle", "chat", "Guten Morgen"); err != nil {
		t.Fatal(err)
	}
	warte(t, "Chat", func() bool { return hatNachricht(anna, "Guten Morgen") && hatNachricht(ben, "Guten Morgen") })
	for _, f := range [][3]string{{"ben", "datei", "x"}, {"alle", "mail", "x"}, {"ben", "chat", ""}, {"ben", "chat", strings.Repeat("a", maxInhalt+1)}} {
		if anna.sendeNachricht(f[0], f[1], f[2]) == nil {
			t.Error("durfte nicht gehen:", f[0], f[1])
		}
	}
	// Den Absender bestimmt die Leitung, nicht das Mitglied.
	anna.draht.sende(rahmen{N: &nachricht{Von: "chef", An: "ben", Dienst: "chat", Inhalt: "falsch"}})
	warte(t, "Chat", func() bool { return hatNachricht(ben, "falsch") })
	if letzte(ben).N.Von != "anna" {
		t.Error("Absender gefälscht")
	}
	r.chef.raum.tu(anweisung{Aktion: "pause", An: true})
	warte(t, "Pause", func() bool { return anna.zustand(0).Raum.Pause })
	anna.sendeNachricht("ben", "chat", "in der Pause")
	warte(t, "Hinweis", func() bool { return strings.HasPrefix(letzte(anna).Text, "Pause") })
	if hatNachricht(ben, "in der Pause") {
		t.Error("Pause gilt nicht")
	}
}

func TestEndeZuEnde(t *testing.T) {
	r := neueRunde(t)
	anna, ben := r.gast("anna"), r.gast("ben")
	r.chef.raum.tu(anweisung{Aktion: "ende", An: true})
	warte(t, "Umschalten", func() bool { return anna.zustand(0).Raum.Ende && ben.zustand(0).Raum.Ende })
	anna.sendeNachricht("ben", "mail", "streng geheim")
	warte(t, "Brief", func() bool { return hatNachricht(ben, "streng geheim") && hatNachricht(anna, "streng geheim") })
	b, _ := json.Marshal(r.chef.raum.protokoll(0))
	if strings.Contains(string(b), "streng") || !strings.Contains(string(b), `"geheim":{"ben":`) {
		t.Error("Die Leitung darf nur Geheimtext sehen:", string(b))
	}
	anna.sendeNachricht("alle", "chat", "an alle")
	warte(t, "Chat", func() bool { return hatNachricht(ben, "an alle") && hatNachricht(r.chef, "an alle") })
	// Klartext und veränderte Geheimtexte fallen auf.
	anna.draht.sende(rahmen{N: &nachricht{An: "ben", Dienst: "chat", Inhalt: "offen"}})
	warte(t, "Hinweis", func() bool { return strings.Contains(letzte(anna).Text, "umgeschaltet") })
	anna.draht.sende(rahmen{N: &nachricht{An: "ben", Dienst: "chat", Geheim: map[string][]byte{"ben": make([]byte, 40)}}})
	warte(t, "unlesbar", func() bool { return hatNachricht(ben, "(nicht lesbar: Schlüssel passt nicht)") })
	z := func(n *netz, name string) string {
		for _, m := range n.zustand(0).Raum.Mitglieder {
			if m.Name == name {
				return m.Pruef
			}
		}
		return ""
	}
	if z(anna, "ben") == "" || z(anna, "ben") != z(ben, "anna") || z(anna, "ben") == z(anna, "chef") {
		t.Error("Prüfzeichen", z(anna, "ben"), z(ben, "anna"))
	}
}

func TestFalscherCode(t *testing.T) {
	r := neueRunde(t)
	n := r.netz()
	falsch := "AAAA-AAAA"
	for i := range 6 {
		err := n.trittBei(r.adresse(), falsch, "eva")
		if err == nil || i < 5 && err.Error() != "Der Einladungscode stimmt nicht" || i == 5 && !strings.Contains(err.Error(), "Pause") {
			t.Error(i, err)
		}
	}
	if err := n.trittBei(r.adresse(), r.code, "eva"); err == nil {
		t.Error("nach fünf Fehlversuchen ist Pause")
	}
	r.chef.raum.mu.Lock()
	clear(r.chef.raum.fehl)
	r.chef.raum.mu.Unlock()
	if err := n.trittBei(r.adresse(), strings.ToLower(strings.Replace(r.code, "-", " ", 1)), "eva"); err != nil {
		t.Error("klein geschrieben gilt auch:", err)
	}
	if err := r.netz().trittBei(r.adresse(), r.code, "eva"); err == nil || !strings.Contains(err.Error(), "gibt es hier schon") {
		t.Error(err)
	}
}

// Ein falscher Raum, der den Code nicht kennt, darf nichts erfahren und niemanden aufnehmen.
func TestFalscheLeitung(t *testing.T) {
	z, _ := frischesZertifikat()
	l, err := tls.Listen("tcp4", "127.0.0.1:0", &tls.Config{Certificates: []tls.Certificate{z}, MinVersion: tls.VersionTLS13})
	if err != nil {
		t.Fatal(err)
	}
	defer l.Close()
	name := make(chan string, 1)
	go func() {
		c, err := l.Accept()
		if err != nil {
			return
		}
		d := neuerDraht(c)
		r, _ := d.lies(maxVorCode, 5*time.Second)
		d.schreib(rahmen{Nachweis: r.Nachweis}) // zurückspiegeln reicht nicht
		r, _ = d.lies(maxVorCode, 5*time.Second)
		name <- r.Name
	}()
	if _, err := tritteBei(l.Addr().String(), "ACDE-FGHJ", "anna", nil); err == nil || !strings.Contains(err.Error(), "kennt den Einladungscode nicht") {
		t.Error(err)
	}
	if n := <-name; n != "" {
		t.Error("Name verraten:", n)
	}
}

// Jede Verbindung hat eigene Nachweise, ein mitgeschnittener ist wertlos.
func TestNachweisGiltEinmal(t *testing.T) {
	r := neueRunde(t)
	var l [2]nachweise
	for i := range l {
		c, err := tls.Dial("tcp4", r.adresse(), &tls.Config{InsecureSkipVerify: true})
		if err != nil {
			t.Fatal(err)
		}
		defer c.Close()
		if l[i], err = rechneNachweise(c, r.code); err != nil {
			t.Fatal(err)
		}
	}
	if string(l[0].gast) == string(l[1].gast) || string(l[0].gast) == string(l[0].leitung) {
		t.Error("Nachweise gleich")
	}
}

func TestGrenzen(t *testing.T) {
	r := neueRunde(t)
	// Ohne Code: große Rahmen und Unsinn beenden die Verbindung.
	for _, z := range []string{strings.Repeat("a", 5000) + "\n", "kein json\n"} {
		c, err := tls.Dial("tcp4", r.adresse(), &tls.Config{InsecureSkipVerify: true})
		if err != nil {
			t.Fatal(err)
		}
		c.Write([]byte(z))
		c.SetReadDeadline(time.Now().Add(3 * time.Second))
		if n, err := c.Read(make([]byte, 10)); err == nil {
			t.Error("Antwort auf Unsinn", n)
		} else if ne, ok := err.(net.Error); ok && ne.Timeout() {
			t.Error("Verbindung blieb offen")
		}
		c.Close()
	}
	// Älteres TLS geht nicht.
	if _, err := tls.Dial("tcp4", r.adresse(), &tls.Config{InsecureSkipVerify: true, MaxVersion: tls.VersionTLS12}); err == nil {
		t.Error("TLS 1.2 angenommen")
	}
	anna, ben := r.gast("anna"), r.gast("ben")
	for range 60 {
		anna.sendeNachricht("ben", "chat", "Flut")
	}
	warte(t, "Bremse", func() bool { return strings.HasPrefix(letzte(anna).Text, "Langsam") })
	if n := len(ben.zustand(0).Post); n > 35 {
		t.Error("nicht gebremst:", n)
	}
	r.chef.raum.mu.Lock()
	for i := len(r.chef.raum.teile); i < hoechstens; i++ {
		r.chef.raum.teile = append(r.chef.raum.teile, &teil{mitglied: mitglied{Name: fmt.Sprint("x", i)}, zu: func(rahmen) {}})
	}
	r.chef.raum.mu.Unlock()
	if err := r.netz().trittBei(r.adresse(), r.code, "zuviel"); err == nil || !strings.Contains(err.Error(), "voll") {
		t.Error(err)
	}
}

func TestSchliessen(t *testing.T) {
	r := neueRunde(t)
	anna, ben := r.gast("anna"), r.gast("ben")
	r.chef.raum.tu(anweisung{Aktion: "entferne", Name: "ben"})
	warte(t, "entfernt", func() bool { return ben.zustand(0).Raum == nil })
	if !strings.Contains(letzte(ben).Text, "genommen") {
		t.Error(letzte(ben))
	}
	r.chef.verlasse()
	warte(t, "geschlossen", func() bool { return anna.zustand(0).Raum == nil })
	if c, err := net.Dial("tcp4", r.adresse()); err == nil {
		c.Close()
		t.Error("der Port ist noch offen")
	}
	// Auch das Ende der Brücke schließt den Raum.
	ctx, ende := context.WithCancel(t.Context())
	n := neuesNetz(ctx)
	n.port = r.port
	if err := n.oeffne("Raum", "chef"); err != nil {
		t.Fatal(err)
	}
	ende()
	warte(t, "Port zu", func() bool {
		c, err := net.Dial("tcp4", r.adresse())
		if err == nil {
			c.Close()
		}
		return err != nil
	})
}

func TestTopologie(t *testing.T) {
	r := neueRunde(t)
	anna, ben, cem := r.gast("anna"), r.gast("ben"), r.gast("cem")
	_ = ben
	ping := func(ziel string) string {
		a, err := anna.pingRaum(t.Context(), ziel)
		if err != nil {
			return err.Error()
		}
		return strings.Join(a.Weg, " ")
	}
	tu := func(a anweisung) {
		if err := r.chef.raum.tu(a); err != nil {
			t.Fatal(err)
		}
	}
	for _, f := range []struct{ art, weg, ohneBen string }{
		{"stern", "anna chef cem", "anna chef cem"}, {"linie", "anna ben cem", "Kein Weg zu cem"},
		{"ring", "anna ben cem", "anna chef cem"}, {"masche", "anna cem", "anna cem"},
	} {
		tu(anweisung{Aktion: "topologie", Wert: f.art})
		if w := ping("cem"); w != f.weg && f.art != "ring" && f.art != "masche" || strings.HasPrefix(w, "Kein") {
			t.Error(f.art, w)
		}
		tu(anweisung{Aktion: "ausfall", Name: "ben", An: true})
		if w := ping("cem"); w != f.ohneBen {
			t.Error(f.art, "ohne ben:", w)
		}
		tu(anweisung{Aktion: "ausfall", Name: "ben"})
	}
	if w := ping("niemand"); w != "niemand ist nicht im Raum" {
		t.Error(w)
	}
	if a, err := cem.pingRaum(t.Context(), "cem"); err != nil || len(a.Weg) != 1 {
		t.Error(a, err)
	}
	for n := 2; n < 12; n++ {
		da := map[[2]int]bool{}
		for _, k := range kanten("masche", n) {
			if a, b := min(k[0], k[1]), max(k[0], k[1]); a == b || da[[2]int{a, b}] {
				t.Error("Kante doppelt", n, k)
			} else {
				da[[2]int{a, b}] = true
			}
		}
	}
}

func TestEchtesPing(t *testing.T) {
	n := neuesNetz(t.Context())
	rief := 0
	antwort := "64 bytes from 127.0.0.1: icmp_seq=1 ttl=64 time=0.05 ms"
	n.rufe = func(_ context.Context, ip string) (string, error) { rief++; return antwort, nil }
	geht := func(z string) error { n.letzter = time.Time{}; _, err := n.pingEcht(t.Context(), z); return err }
	if geht("127.0.0.1") == nil {
		t.Error("ausgeschaltet")
	}
	n.lokalAn = true
	for _, z := range []string{"8.8.8.8", "::1", "-f", "127.0.0.1;ls"} {
		if geht(z) == nil {
			t.Error(z)
		}
	}
	if rief != 0 {
		t.Error("ping wurde aufgerufen")
	}
	for i := 1; i <= 11; i++ {
		if err := geht(fmt.Sprintf("127.0.0.%d", i)); (err == nil) != (i <= 10) {
			t.Error(i, err)
		}
	}
	if _, err := n.pingEcht(t.Context(), "127.0.0.1"); err != nil {
		t.Error(err)
	}
	if _, err := n.pingEcht(t.Context(), "127.0.0.1"); err == nil {
		t.Error("zu schnell")
	}
	antwort = "Antwort von 10.0.0.5: Zielhost nicht erreichbar."
	if geht("127.0.0.1") == nil {
		t.Error("keine TTL, keine Antwort")
	}
	antwort = "Antwort von 10.0.0.7: Bytes=32 Zeit<1ms TTL=128"
	if err := geht("127.0.0.1"); err != nil {
		t.Error(err)
	}
}

func TestEingaben(t *testing.T) {
	for n, gut := range map[string]bool{"anna": true, "jörg-2": true, "Anna": false, "alle": false, "2a": false, "": false, "a b": false, "sechzehnzeichenx": false, "../a": false} {
		if (pruefeName(n) == nil) != gut {
			t.Error(n)
		}
	}
	for a, gut := range map[string]bool{"10.1.2.3": true, "192.168.0.4:9000": true, "8.8.8.8": false, "example.org": false, "10.1.2.3:80": false, "[::1]:8766": false} {
		if _, err := leseAdresse(a); (err == nil) != gut {
			t.Error(a, err)
		}
	}
	if c := neuerCode(); len(c) != 9 || strings.ContainsAny(c, "0O1IL5S8B2Z") {
		t.Error(c)
	}
}

func TestSucheRaeume(t *testing.T) {
	r := neueRunde(t)
	l := sucheRaeume(r.port)
	if len(l) == 0 || l[0].Raum != "Raum 104" {
		t.Error(l)
	}
}

func TestNetzNurFuerDieWebsite(t *testing.T) {
	w := neueBruecke([]string{seite})
	w.netz.port = freierPort(t)
	ruf := func(methode, pfad, von, art, body string) *httptest.ResponseRecorder {
		q := httptest.NewRequest(methode, pfad, strings.NewReader(body))
		q.Header.Set("Origin", von)
		q.Header.Set("Content-Type", art)
		r := httptest.NewRecorder()
		w.ServeHTTP(r, q)
		return r
	}
	j := "application/json"
	auf := `{"raum":"Raum 1","name":"chef"}`
	if ruf("POST", "/netz/oeffne", "https://boese.example", j, auf).Code != 403 || ruf("POST", "/netz/oeffne", seite, "text/plain", auf).Code != 415 || w.netz.stand != nil {
		t.Error("fremde Website")
	}
	if r := ruf("POST", "/netz/leitung", seite, j, `{"aktion":"pause","ein":true}`); r.Code != 403 {
		t.Error(r.Code)
	}
	if r := ruf("POST", "/netz/oeffne", seite, j, auf); r.Code != 200 || !strings.Contains(r.Body.String(), `"code":"`) {
		t.Error(r.Code, r.Body)
	}
	if r := ruf("POST", "/netz/leitung", seite, j, `{"aktion":"pause","ein":true}`); r.Code != 200 || !strings.Contains(r.Body.String(), `"pause":true`) {
		t.Error(r.Code, r.Body)
	}
	if r := ruf("GET", "/netz/post?ab=0", seite, j, ""); r.Code != 200 {
		t.Error(r.Code)
	}
	if r := ruf("POST", "/netz/verlasse", seite, j, "{}"); r.Code != 200 || w.netz.stand != nil {
		t.Error(r.Code)
	}
}
