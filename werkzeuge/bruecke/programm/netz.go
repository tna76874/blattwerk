package main

import (
	"context"
	"encoding/json"
	"io"
	"maps"
	"net/http"
	"net/netip"
	"os"
	"os/exec"
	"regexp"
	"runtime"
	"slices"
	"strconv"
	"strings"
	"sync"
	"time"
)

// netz ist die Schnittstelle zwischen der Website und dem Klassennetz, unter /netz.
type netz struct {
	wechsel sync.Mutex // immer nur ein Öffnen, Beitreten oder Verlassen
	mu      sync.Mutex
	lauf    int // zählt die Räume, damit nichts aus einem alten Raum ankommt
	raum    *leitung
	draht   *draht
	stand   *raumstand
	name    string
	schloss schloss
	nr      int64
	post    []ereignis
	neu     chan struct{}
	proben  map[int64]chan probe
	probe   int64
	lokalAn bool
	ziele   map[netip.Addr]time.Time
	letzter time.Time
	zuletzt time.Time // letzte Anfrage der Website
	port    int
	rufe    func(context.Context, string) (string, error)
}

type ereignis struct {
	Nr   int64      `json:"nr"`
	N    *nachricht `json:"n,omitempty"`
	Text string     `json:"text,omitempty"` // Hinweis
}

type netzstand struct {
	Nr      int64       `json:"nr"`
	Ich     string      `json:"ich"`
	Leitung bool        `json:"leitung"`
	Code    string      `json:"code,omitempty"`
	Adresse string      `json:"adresse,omitempty"`
	Raum    *raumstand  `json:"raum,omitempty"`
	Lokal   bool        `json:"lokal"`
	Rechner string      `json:"rechner,omitempty"`
	Netze   []anschluss `json:"netze,omitempty"`
	Post    []ereignis  `json:"post"`
}

func neuesNetz(ende context.Context) *netz {
	n := &netz{neu: make(chan struct{}), proben: map[int64]chan probe{}, ziele: map[netip.Addr]time.Time{}, port: raumPort, rufe: systemPing, nr: time.Now().UnixMilli()}
	go func() {
		uhr := time.NewTicker(time.Minute)
		defer uhr.Stop()
		for {
			select {
			case <-ende.Done():
				n.verlasse()
				return
			case <-uhr.C:
				// Ist die Website seit zehn Minuten zu, bleibt auch kein Raum offen.
				n.mu.Lock()
				alt := n.stand != nil && time.Since(n.zuletzt) > 10*time.Minute
				n.mu.Unlock()
				if alt {
					n.verlasse()
				}
			}
		}
	}()
	return n
}

// merke braucht n.mu.
func (n *netz) merke(e ereignis) {
	n.nr++
	if e.N != nil || e.Text != "" {
		e.Nr = n.nr
		if n.post = append(n.post, e); len(n.post) > 400 {
			n.post = slices.Clone(n.post[100:])
		}
	}
	close(n.neu)
	n.neu = make(chan struct{})
}

func (n *netz) empfang(lauf int, r rahmen) {
	n.mu.Lock()
	defer n.mu.Unlock()
	if lauf != n.lauf {
		return
	}
	switch {
	case r.Raum != nil:
		n.stand = r.Raum
		n.merke(ereignis{})
	case r.N != nil:
		k := *r.N
		n.oeffneBrief(&k)
		n.merke(ereignis{N: &k})
	case r.P != nil && r.P.Antwort:
		if c := n.proben[r.P.ID]; c != nil {
			delete(n.proben, r.P.ID)
			c <- *r.P
		}
	case r.P != nil:
		go n.schicke(rahmen{P: &probe{ID: r.P.ID, An: r.P.Von, Antwort: true, Weg: r.P.Weg}})
	case r.Schluss:
		n.raeume()
		n.merke(ereignis{Text: r.Fehler})
	case r.Fehler != "":
		n.merke(ereignis{Text: r.Fehler})
	}
}

// raeume braucht n.mu.
func (n *netz) raeume() {
	n.lauf++
	n.raum, n.draht, n.stand, n.name = nil, nil, nil, ""
	n.post = nil
}

func (n *netz) schluesselVon(name string) []byte {
	if n.stand != nil {
		for _, m := range n.stand.Mitglieder {
			if m.Name == name {
				return m.Schluessel
			}
		}
	}
	return nil
}

// oeffneBrief entschlüsselt, was für dieses Mitglied bestimmt ist. Der Geheimtext bleibt zum Ansehen dabei.
func (n *netz) oeffneBrief(k *nachricht) {
	if k.Geheim == nil {
		return
	}
	fremd, eintrag := k.Von, n.name
	if k.Von == n.name { // die eigene Nachricht: der gemeinsame Schlüssel ist auf beiden Seiten gleich
		for e := range k.Geheim {
			fremd, eintrag = e, e
			break
		}
	}
	g := k.Geheim[eintrag]
	t, err := n.schloss.auf(n.schluesselVon(fremd), g, k)
	if err != nil {
		t = "(nicht lesbar: Schlüssel passt nicht)"
	}
	k.Inhalt, k.Geheim = t, map[string][]byte{eintrag: g}
}

func (n *netz) schicke(r rahmen) error {
	n.mu.Lock()
	raum, d := n.raum, n.draht
	n.mu.Unlock()
	switch {
	case raum != nil:
		raum.vonLeitung(r)
	case d != nil:
		d.sende(r)
	default:
		return nein{409, "Du bist in keinem Raum"}
	}
	return nil
}

func (n *netz) sendeNachricht(an, dienst, inhalt string) error {
	k := nachricht{An: an, Dienst: dienst, Inhalt: inhalt}
	if err := pruefeNachricht(&k, false); err != nil {
		return err
	}
	n.mu.Lock()
	if n.stand == nil {
		n.mu.Unlock()
		return nein{409, "Du bist in keinem Raum"}
	}
	k.Von = n.name
	if n.stand.Ende {
		k.Geheim = map[string][]byte{}
		for _, m := range n.stand.Mitglieder {
			if m.Name == an || an == "alle" && m.Name != n.name {
				g, err := n.schloss.zu(m.Schluessel, &k)
				if err != nil {
					n.mu.Unlock()
					return err
				}
				k.Geheim[m.Name] = g
			}
		}
		k.Inhalt = ""
		if len(k.Geheim) == 0 {
			n.mu.Unlock()
			return nein{404, "Niemand da, der das lesen könnte"}
		}
	}
	n.mu.Unlock()
	return n.schicke(rahmen{N: &k})
}

func (n *netz) oeffne(raum, name string) error {
	return n.betrete(name, func(lauf int, s schloss) (*leitung, *draht, error) {
		l, err := oeffneRaum(raum, name, n.port, s.k.PublicKey().Bytes(), func(r rahmen) { n.empfang(lauf, r) })
		return l, nil, err
	})
}

func (n *netz) trittBei(adresse, code, name string) error {
	return n.betrete(name, func(_ int, s schloss) (*leitung, *draht, error) {
		d, err := tritteBei(adresse, code, name, s.k.PublicKey().Bytes())
		return nil, d, err
	})
}

func (n *netz) betrete(name string, tu func(int, schloss) (*leitung, *draht, error)) error {
	if !n.wechsel.TryLock() {
		return nein{409, "Einen Moment, die Verbindung wird gerade aufgebaut"}
	}
	defer n.wechsel.Unlock()
	n.mu.Lock()
	if n.stand != nil {
		n.mu.Unlock()
		return nein{409, "Du bist schon in einem Raum"}
	}
	n.raeume()
	lauf := n.lauf
	n.name, n.schloss = name, neuesSchloss()
	s := n.schloss
	n.mu.Unlock()
	l, d, err := tu(lauf, s)
	if err != nil {
		return err
	}
	n.mu.Lock()
	n.raum, n.draht = l, d
	n.mu.Unlock()
	if d != nil {
		n.empfang(lauf, *d.erster)
		go d.schreibe()
		go func() {
			for {
				r, err := d.lies(maxZeile, lebenszeit)
				if err != nil {
					r = rahmen{Fehler: "Die Verbindung zum Raum ist abgebrochen.", Schluss: true}
				}
				n.empfang(lauf, r)
				if r.Schluss {
					d.schliesse()
					return
				}
			}
		}()
	}
	return nil
}

func (n *netz) verlasse() {
	n.mu.Lock()
	raum, d := n.raum, n.draht
	if n.stand != nil {
		n.raeume()
		n.merke(ereignis{})
	}
	n.mu.Unlock()
	if raum != nil {
		raum.schliesse()
	}
	if d != nil {
		d.schliesse()
	}
}

func (n *netz) zustand(ab int64) netzstand {
	n.mu.Lock()
	defer n.mu.Unlock()
	z := netzstand{Nr: n.nr, Lokal: n.lokalAn, Post: []ereignis{}}
	for _, e := range n.post {
		if e.Nr > ab {
			z.Post = append(z.Post, e)
		}
	}
	if n.lokalAn {
		z.Rechner, _ = os.Hostname()
		z.Netze = anschluesse()
	}
	if n.stand != nil {
		s := *n.stand
		s.Mitglieder = slices.Clone(s.Mitglieder)
		for i, m := range s.Mitglieder {
			if m.Name != n.name {
				s.Mitglieder[i].Pruef = n.schloss.pruefzeichen(m.Schluessel)
			}
		}
		z.Raum, z.Ich = &s, n.name
		if n.raum != nil {
			z.Leitung, z.Code = true, n.raum.code
			z.Adresse = eigeneAdresse()
			if n.port != raumPort {
				z.Adresse += ":" + strconv.Itoa(n.port)
			}
		}
	}
	return z
}

type pingAntwort struct {
	Ms  float64  `json:"ms"`
	Weg []string `json:"weg,omitempty"`
	Raw string   `json:"raw,omitempty"`
}

// pingRaum schickt eine Probe zu einem Mitglied und misst, wann die Antwort da ist.
func (n *netz) pingRaum(ctx context.Context, name string) (a pingAntwort, err error) {
	c := make(chan probe, 1)
	n.mu.Lock()
	n.probe++
	id := n.probe
	n.proben[id] = c
	n.mu.Unlock()
	defer func() { n.mu.Lock(); delete(n.proben, id); n.mu.Unlock() }()
	start := time.Now()
	if err := n.schicke(rahmen{P: &probe{ID: id, An: name}}); err != nil {
		return a, err
	}
	select {
	case p := <-c:
		switch p.Fehler {
		case "":
			return pingAntwort{Ms: float64(time.Since(start).Microseconds()) / 1000, Weg: p.Weg}, nil
		case "unbekannt":
			return a, nein{404, name + " ist nicht im Raum"}
		}
		return a, nein{504, "Kein Weg zu " + name}
	case <-time.After(3 * time.Second):
		return a, nein{504, "Zeitüberschreitung"}
	case <-ctx.Done():
		return a, ctx.Err()
	}
}

var zeitWort = regexp.MustCompile(`(?i)[=<] ?([0-9]+(?:[.,][0-9]+)?) ?ms`)

// pingEcht benutzt das ping des Betriebssystems: nur Adressen im eigenen Netz, einzeln und gebremst, damit daraus kein Absuchen wird.
func (n *netz) pingEcht(ctx context.Context, t string) (a pingAntwort, err error) {
	ip, err := netip.ParseAddr(t)
	if err != nil || !ip.Is4() {
		return a, nein{400, "Das ist weder ein Name aus dem Raum noch eine IPv4-Adresse"}
	}
	eigen := ip.IsLoopback() || slices.ContainsFunc(anschluesse(), func(x anschluss) bool { return x.netz.Contains(ip) })
	n.mu.Lock()
	jetzt := time.Now()
	maps.DeleteFunc(n.ziele, func(_ netip.Addr, z time.Time) bool { return jetzt.Sub(z) > time.Minute })
	_, kennt := n.ziele[ip]
	switch {
	case !n.lokalAn:
		err = nein{403, "Echte Adressen sind ausgeschaltet. Einschalten: Seite „Klassennetz“, Abschnitt „Dieser PC“"}
	case !eigen:
		err = nein{403, "Erlaubt sind nur Adressen im eigenen Netz"}
	case jetzt.Sub(n.letzter) < 400*time.Millisecond || !kennt && len(n.ziele) >= 10:
		err = nein{429, "Langsam: höchstens zehn verschiedene Adressen je Minute, eine nach der anderen"}
	default:
		n.letzter = jetzt
		if !kennt {
			n.ziele[ip] = jetzt
		}
	}
	n.mu.Unlock()
	if err != nil {
		return a, err
	}
	aus, err := n.rufe(ctx, ip.String())
	// Windows meldet auch bei „Zielhost nicht erreichbar“ Erfolg, eine echte Antwort nennt immer die TTL.
	if m := zeitWort.FindStringSubmatch(aus); m != nil && strings.Contains(strings.ToLower(aus), "ttl=") {
		a.Ms, _ = strconv.ParseFloat(strings.Replace(m[1], ",", ".", 1), 64)
		return a, nil
	}
	if _, fehlt := err.(*exec.Error); fehlt {
		return a, nein{501, "Auf diesem PC gibt es kein ping"}
	}
	return a, nein{504, "Keine Antwort"}
}

func systemPing(ctx context.Context, ip string) (string, error) {
	ctx, halt := context.WithTimeout(ctx, 4*time.Second)
	defer halt()
	arg := []string{"-n", "-c", "1", "-W", "2", ip}
	switch runtime.GOOS {
	case "windows":
		arg = []string{"-n", "1", "-w", "2000", ip}
	case "darwin":
		arg = []string{"-n", "-c", "1", "-t", "2", ip}
	}
	k := exec.CommandContext(ctx, "ping", arg...)
	versteckt(k)
	b, err := k.CombinedOutput()
	return string(b), err
}

type netzauftrag struct {
	Raum    string `json:"raum"`
	Name    string `json:"name"`
	Adresse string `json:"adresse"`
	Code    string `json:"code"`
	An      string `json:"an"`
	Dienst  string `json:"dienst"`
	Inhalt  string `json:"inhalt"`
	Ziel    string `json:"ziel"`
	Lokal   bool   `json:"lokal"`
	Aktion  string `json:"aktion"`
	Wert    string `json:"wert"`
	Ein     bool   `json:"ein"`
}

func (n *netz) bediene(q *http.Request) (any, error) {
	n.mu.Lock()
	n.zuletzt = time.Now()
	n.mu.Unlock()
	pfad := strings.TrimPrefix(q.URL.Path, "/netz")
	ab, _ := strconv.ParseInt(q.URL.Query().Get("ab"), 10, 64)
	if q.Method == http.MethodGet {
		switch pfad {
		case "":
			return n.zustand(ab), nil
		case "/post": // wartet, bis es etwas Neues gibt
			n.mu.Lock()
			neu, nr := n.neu, n.nr
			n.mu.Unlock()
			if nr <= ab {
				select {
				case <-neu:
				case <-time.After(20 * time.Second):
				case <-q.Context().Done():
				}
			}
			return n.zustand(ab), nil
		case "/suche":
			return sucheRaeume(n.port), nil
		case "/protokoll":
			n.mu.Lock()
			r := n.raum
			n.mu.Unlock()
			if r == nil {
				return nil, nein{403, "Das sieht nur die Raumleitung"}
			}
			return r.protokoll(ab), nil
		}
		return nil, nein{404, "Das gibt es im Klassennetz nicht"}
	}
	if !istJSON(q) {
		return nil, nein{415, "Nur JSON"}
	}
	var a netzauftrag
	if json.NewDecoder(io.LimitReader(q.Body, 6*maxInhalt+2000)).Decode(&a) != nil {
		return nil, nein{400, "Unlesbar oder zu lang"}
	}
	switch pfad {
	case "/oeffne":
		return n.danach(n.oeffne(strings.TrimSpace(a.Raum), a.Name))
	case "/beitritt":
		return n.danach(n.trittBei(a.Adresse, a.Code, a.Name))
	case "/verlasse":
		n.verlasse()
		return n.danach(nil)
	case "/sende":
		return map[string]bool{"ok": true}, n.sendeNachricht(a.An, a.Dienst, a.Inhalt)
	case "/leitung":
		n.mu.Lock()
		r := n.raum
		n.mu.Unlock()
		if r == nil {
			return nil, nein{403, "Das darf nur die Raumleitung"}
		}
		return n.danach(r.tu(anweisung{a.Aktion, a.Name, a.Wert, a.Ein}))
	case "/lokal":
		n.mu.Lock()
		n.lokalAn = a.Lokal
		n.merke(ereignis{})
		n.mu.Unlock()
		return n.danach(nil)
	case "/ping":
		if _, err := netip.ParseAddr(a.Ziel); err == nil {
			return n.pingEcht(q.Context(), a.Ziel)
		}
		if err := pruefeName(a.Ziel); err != nil {
			return nil, nein{400, "Das ist weder ein Name aus dem Raum noch eine Adresse"}
		}
		return n.pingRaum(q.Context(), a.Ziel)
	}
	return nil, nein{404, "Das gibt es im Klassennetz nicht"}
}

func (n *netz) danach(err error) (any, error) {
	if err != nil {
		return nil, err
	}
	return n.zustand(1 << 62), nil
}
