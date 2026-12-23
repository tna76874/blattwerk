package main

import (
	"bufio"
	"crypto/aes"
	"crypto/cipher"
	"crypto/ecdh"
	"crypto/ecdsa"
	"crypto/elliptic"
	"crypto/hkdf"
	"crypto/hmac"
	"crypto/pbkdf2"
	"crypto/rand"
	"crypto/sha256"
	"crypto/tls"
	"crypto/x509"
	"crypto/x509/pkix"
	"encoding/binary"
	"encoding/json"
	"errors"
	"fmt"
	"io"
	"math/big"
	"net"
	"net/netip"
	"regexp"
	"slices"
	"strings"
	"sync"
	"time"
	"unicode/utf8"
)

// Klassennetz: Eine Brücke öffnet einen Raum (leitung.go), die anderen treten mit Einladungscode bei (gast.go).
// Zwischen den Rechnern laufen nur die Rahmen unten, jeweils eine Zeile JSON über TLS 1.3. Es gibt keinen Weg zu Dateien,
// Befehlen oder anderen Rechnern. Gespeichert wird nichts, alles steht nur im Arbeitsspeicher.

const (
	raumPort     = 8766
	hoechstens   = 40               // Mitglieder
	maxInhalt    = 64_000           // Zeichen einer Nachricht in Byte
	maxZeile     = 6_000_000        // ein Rahmen; Ende zu Ende trägt je Mitglied einen eigenen Geheimtext
	maxVorCode   = 2_000            // solange der Code nicht geprüft ist
	raumDauer    = 4 * time.Hour    // danach schließt der Raum von selbst
	lebenszeit   = 35 * time.Second // ohne Lebenszeichen gilt eine Verbindung als tot
	codeZeichen  = "ACDEFGHJKMNPQRTUVWXY34679"
	runden       = 200_000
	exporterName = "EXPORTER-blattwerk-klassennetz"
)

var netzDienste = []string{"chat", "mail", "spiel", "text", "web"}

type nachricht struct {
	Nr       int64             `json:"nr,omitempty"`
	Zeit     int64             `json:"zeit,omitempty"` // Millisekunden seit 1970
	Von      string            `json:"von"`
	An       string            `json:"an"` // Name oder „alle“
	Dienst   string            `json:"dienst"`
	Inhalt   string            `json:"inhalt,omitempty"`
	Geheim   map[string][]byte `json:"geheim,omitempty"` // Ende zu Ende: je Empfänger ein Geheimtext
	Weg      []string          `json:"weg,omitempty"`
	Verpasst []string          `json:"verpasst,omitempty"` // bei „alle“: diese Mitglieder waren nicht erreichbar
}

type probe struct {
	ID      int64    `json:"id"`
	Von     string   `json:"von"`
	An      string   `json:"an"`
	Antwort bool     `json:"antwort,omitempty"`
	Weg     []string `json:"weg,omitempty"`
	Fehler  string   `json:"fehler,omitempty"`
}

type mitglied struct {
	Name       string `json:"name"`
	Adresse    string `json:"adresse,omitempty"`
	Aus        bool   `json:"aus,omitempty"` // spielt „Ausfall“
	Schluessel []byte `json:"schluessel,omitempty"`
	Pruef      string `json:"pruef,omitempty"` // Prüfzeichen, nur für die eigene Website
}

type raumstand struct {
	Raum       string      `json:"raum"`
	Leitung    string      `json:"leitung"`
	Topologie  string      `json:"topologie"`
	Pause      bool        `json:"pause"`
	Ende       bool        `json:"ende"` // Ende-zu-Ende-Verschlüsselung
	Mitglieder []mitglied  `json:"mitglieder"`
	Kanten     [][2]string `json:"kanten"`
}

// rahmen ist alles, was zwischen zwei Brücken läuft. Genau ein Feld ist gesetzt (Name kommt mit Schluessel).
type rahmen struct {
	Nachweis   []byte     `json:"nachweis,omitempty"`
	Name       string     `json:"name,omitempty"`
	Schluessel []byte     `json:"schluessel,omitempty"`
	Fehler     string     `json:"fehler,omitempty"`
	Schluss    bool       `json:"schluss,omitempty"` // nach diesem Fehler ist die Verbindung zu Ende
	Raum       *raumstand `json:"raum,omitempty"`
	N          *nachricht `json:"n,omitempty"`
	P          *probe     `json:"p,omitempty"`
	Leben      bool       `json:"leben,omitempty"`
}

var (
	gutName = regexp.MustCompile(`^[a-zäöüß][a-zäöüß0-9-]{0,14}$`)
	gutRaum = regexp.MustCompile(`^[\p{L}\p{N}][\p{L}\p{N} .-]{0,29}$`)
	belegt  = []string{"alle", "system", "localhost"}
)

func pruefeName(n string) error {
	if !gutName.MatchString(n) || slices.Contains(belegt, n) {
		return nein{400, "Der Name braucht 1 bis 15 Zeichen: kleine Buchstaben, Ziffern und Bindestrich, vorn ein Buchstabe"}
	}
	return nil
}

func neuerCode() string {
	b := make([]byte, 8)
	for i := range b {
		n, err := rand.Int(rand.Reader, big.NewInt(int64(len(codeZeichen))))
		if err != nil {
			panic(err)
		}
		b[i] = codeZeichen[n.Int64()]
	}
	return string(b[:4]) + "-" + string(b[4:])
}

// leseCode verzeiht Kleinschreibung, Leerzeichen und fehlenden Strich.
func leseCode(t string) (string, error) {
	t = strings.Map(func(r rune) rune {
		if strings.ContainsRune(" -–\t", r) {
			return -1
		}
		return r
	}, strings.ToUpper(t))
	if len(t) != 8 || strings.Trim(t, codeZeichen) != "" {
		return "", nein{400, "Der Einladungscode hat zwei Blöcke mit je vier Zeichen"}
	}
	return t[:4] + "-" + t[4:], nil
}

// Ein Nachweis zeigt, dass jemand den Code kennt, ohne ihn zu verraten. Er gilt nur für genau diese TLS-Verbindung:
// Wer sich dazwischensetzt, hat zwei Verbindungen mit verschiedenen Schlüsseln, und beide Nachweise passen nicht.
type nachweise struct{ gast, leitung []byte }

func rechneNachweise(c *tls.Conn, code string) (nachweise, error) {
	z := c.ConnectionState()
	if z.Version != tls.VersionTLS13 {
		return nachweise{}, errors.New("TLS 1.3 nötig")
	}
	salz, err := z.ExportKeyingMaterial(exporterName, nil, 32)
	if err != nil {
		return nachweise{}, err
	}
	k, err := pbkdf2.Key(sha256.New, code, salz, runden, 32)
	if err != nil {
		return nachweise{}, err
	}
	mac := func(t string) []byte { h := hmac.New(sha256.New, k); h.Write([]byte(t)); return h.Sum(nil) }
	return nachweise{mac("gast"), mac("leitung")}, nil
}

// frischesZertifikat gilt nur für einen Raum. Vertrauen entsteht nicht daraus, sondern aus dem Code.
func frischesZertifikat() (tls.Certificate, error) {
	k, err := ecdsa.GenerateKey(elliptic.P256(), rand.Reader)
	if err != nil {
		return tls.Certificate{}, err
	}
	v := &x509.Certificate{SerialNumber: big.NewInt(1), Subject: pkix.Name{CommonName: "blattwerk"}, NotBefore: time.Now().Add(-time.Hour), NotAfter: time.Now().Add(24 * time.Hour)}
	d, err := x509.CreateCertificate(rand.Reader, v, v, &k.PublicKey, k)
	return tls.Certificate{Certificate: [][]byte{d}, PrivateKey: k}, err
}

// imLan: Verbunden wird nur innerhalb des lokalen Netzes.
func imLan(a netip.Addr) bool {
	a = a.Unmap()
	return a.IsPrivate() || a.IsLoopback() || a.IsLinkLocalUnicast()
}

// draht liest und schreibt Rahmen. Geschrieben wird aus einem Puffer, damit eine langsame Verbindung niemanden aufhält.
type draht struct {
	c      net.Conn
	l      *bufio.Reader
	raus   chan rahmen
	zu     chan struct{}
	erster *rahmen
	einm   sync.Once
}

func neuerDraht(c net.Conn) *draht {
	return &draht{c: c, l: bufio.NewReaderSize(c, 64_000), raus: make(chan rahmen, 200), zu: make(chan struct{})}
}

func (d *draht) lies(grenze int, frist time.Duration) (rahmen, error) {
	var r rahmen
	d.c.SetReadDeadline(time.Now().Add(frist))
	var z []byte
	for {
		t, err := d.l.ReadSlice('\n')
		if len(z)+len(t) > grenze {
			return r, errors.New("Rahmen zu groß")
		}
		z = append(z, t...)
		if err == nil {
			break
		}
		if !errors.Is(err, bufio.ErrBufferFull) {
			return r, err
		}
	}
	return r, json.Unmarshal(z, &r)
}

func (d *draht) schreib(r rahmen) error {
	d.c.SetWriteDeadline(time.Now().Add(15 * time.Second))
	e := json.NewEncoder(d.c)
	e.SetEscapeHTML(false)
	return e.Encode(r)
}

// schreibe läuft nebenher, bis der Draht zu ist, und schickt Lebenszeichen.
func (d *draht) schreibe() {
	uhr := time.NewTicker(10 * time.Second)
	defer uhr.Stop()
	defer d.schliesse()
	for {
		r := rahmen{Leben: true}
		select {
		case r = <-d.raus:
		case <-uhr.C:
		case <-d.zu:
			return
		}
		if d.schreib(r) != nil || r.Schluss {
			return
		}
	}
}

// sende stellt ein. Läuft der Puffer voll, ist die Gegenseite zu langsam und wird getrennt.
func (d *draht) sende(r rahmen) {
	select {
	case d.raus <- r:
	case <-d.zu:
	default:
		d.schliesse()
	}
}

func (d *draht) schliesse() { d.einm.Do(func() { close(d.zu); d.c.Close() }) }

func pruefeNachricht(n *nachricht, ende bool) error {
	switch {
	case !slices.Contains(netzDienste, n.Dienst):
		return nein{400, "Diesen Dienst gibt es im Klassennetz nicht"}
	case ende && (n.Inhalt != "" || len(n.Geheim) == 0) || !ende && len(n.Geheim) > 0:
		return nein{409, "Die Verschlüsselung wurde gerade umgeschaltet. Bitte noch einmal senden"}
	case !ende && (n.Inhalt == "" || !utf8.ValidString(n.Inhalt)):
		return nein{400, "Die Nachricht ist leer"}
	case len(n.Inhalt) > maxInhalt || len(n.Geheim) > hoechstens || slices.ContainsFunc(werte(n.Geheim), func(b []byte) bool { return len(b) > maxInhalt+28 }):
		return nein{413, "Die Nachricht ist zu lang"}
	case n.An == "alle" && n.Dienst != "chat" && n.Dienst != "text":
		return nein{400, "An alle geht nur im Chat"}
	}
	return nil
}

func werte(m map[string][]byte) (l [][]byte) {
	for _, b := range m {
		l = append(l, b)
	}
	return
}

// ---------- Ende zu Ende: Die Schlüssel liegen in der Brücke jedes Mitglieds und gelten nur für einen Raum.

type schloss struct{ k *ecdh.PrivateKey }

func neuesSchloss() schloss {
	k, err := ecdh.X25519().GenerateKey(rand.Reader)
	if err != nil {
		panic(err)
	}
	return schloss{k}
}

func paar(a, b []byte) []byte {
	if string(a) > string(b) {
		a, b = b, a
	}
	return append(slices.Clone(a), b...)
}

// pruefzeichen ist auf beiden Seiten gleich, wenn niemand die öffentlichen Schlüssel vertauscht hat.
func (s schloss) pruefzeichen(fremd []byte) string {
	h := sha256.Sum256(append([]byte("blattwerk-pruefzeichen"), paar(s.k.PublicKey().Bytes(), fremd)...))
	n := binary.BigEndian.Uint64(h[:]) % 1_000_000_000_000
	return fmt.Sprintf("%04d %04d %04d", n/100_000_000, n/10_000%10_000, n%10_000)
}

func (s schloss) aead(fremd []byte) (cipher.AEAD, error) {
	p, err := ecdh.X25519().NewPublicKey(fremd)
	if err != nil {
		return nil, err
	}
	g, err := s.k.ECDH(p)
	if err != nil {
		return nil, err
	}
	k, err := hkdf.Key(sha256.New, g, nil, "blattwerk-ende-zu-ende"+string(paar(s.k.PublicKey().Bytes(), fremd)), 32)
	if err != nil {
		return nil, err
	}
	b, err := aes.NewCipher(k)
	if err != nil {
		return nil, err
	}
	return cipher.NewGCM(b)
}

func kopf(n *nachricht) []byte { return []byte(n.Von + "|" + n.An + "|" + n.Dienst) }

func (s schloss) zu(fremd []byte, n *nachricht) ([]byte, error) {
	a, err := s.aead(fremd)
	if err != nil {
		return nil, err
	}
	iv := make([]byte, a.NonceSize())
	if _, err := io.ReadFull(rand.Reader, iv); err != nil {
		return nil, err
	}
	return a.Seal(iv, iv, []byte(n.Inhalt), kopf(n)), nil
}

func (s schloss) auf(fremd, geheim []byte, n *nachricht) (string, error) {
	a, err := s.aead(fremd)
	if err != nil || len(geheim) < a.NonceSize() {
		return "", errors.New("unlesbar")
	}
	t, err := a.Open(nil, geheim[:a.NonceSize()], geheim[a.NonceSize():], kopf(n))
	return string(t), err
}
