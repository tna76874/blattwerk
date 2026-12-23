package main

import (
	"bytes"
	"context"
	"encoding/json"
	"errors"
	"fmt"
	"io"
	"mime"
	"net/http"
	"slices"
	"strings"
	"sync/atomic"
	"time"
)

const (
	grenze  = 40_000_000
	version = "1.1"
)

type nein struct {
	code int
	text string
}

func (n nein) Error() string { return n.text }

type bruecke struct {
	seiten  []string
	lauf    context.Context // endet mit der Brücke
	beende  context.CancelFunc
	wege    *wege
	netz    *netz
	besucht atomic.Bool                                 // hat die Website schon angefragt?
	hole    func(*http.Request) (*http.Response, error) // für Tests austauschbar
}

func neueBruecke(seiten []string) *bruecke {
	g := neueWege()
	lauf, beende := context.WithCancel(context.Background())
	return &bruecke{lauf: lauf, beende: beende, netz: neuesNetz(lauf), seiten: seiten, wege: g, hole: g.hole}
}

func (w *bruecke) ServeHTTP(r http.ResponseWriter, q *http.Request) {
	h, von := r.Header(), q.Header.Get("Origin")
	h.Set("Vary", "Origin")
	h.Set("Cache-Control", "no-store")
	h.Set("X-Content-Type-Options", "nosniff")
	sag := func(code int, t string) {
		h.Set("Content-Type", "text/plain; charset=utf-8")
		r.WriteHeader(code)
		io.WriteString(r, t)
	}
	if von == "" || !slices.Contains(w.seiten, von) {
		sag(403, "Diese Webseite darf die Brücke nicht benutzen")
		return
	}
	h.Set("Access-Control-Allow-Origin", von)
	if q.Method == http.MethodOptions {
		h.Set("Access-Control-Allow-Methods", "GET, POST")
		h.Set("Access-Control-Allow-Headers", "content-type, accept, git-protocol")
		h.Set("Access-Control-Allow-Private-Network", "true")
		h.Set("Access-Control-Max-Age", "600")
		r.WriteHeader(204)
		return
	}
	w.besucht.Store(true)
	if q.URL.Path == "/" {
		if q.Method == http.MethodPost {
			if err := w.wege.aendere(q); err != nil {
				var n nein
				errors.As(err, &n)
				sag(n.code, n.text)
				return
			}
		}
		h.Set("Content-Type", "application/json")
		json.NewEncoder(r).Encode(w.wege.zustand())
		return
	}
	if q.URL.Path == "/ende" {
		if q.Method != http.MethodPost || !istJSON(q) {
			sag(405, "Nur mit POST")
			return
		}
		sag(200, "Die Brücke ist beendet")
		w.beende()
		return
	}
	if q.URL.Path == "/netz" || strings.HasPrefix(q.URL.Path, "/netz/") {
		a, err := w.netz.bediene(q)
		if err != nil {
			n := nein{500, "Das hat nicht geklappt: " + err.Error()}
			errors.As(err, &n)
			sag(n.code, n.text)
			return
		}
		h.Set("Content-Type", "application/json")
		json.NewEncoder(r).Encode(a)
		return
	}
	a, art, err := w.weiter(q)
	if err != nil {
		var n nein
		if errors.As(err, &n) {
			sag(n.code, n.text)
		} else {
			fmt.Println("Fehler:", err)
			sag(502, "Der Server ist nicht erreichbar. Steht der Computer hinter einem Schul-Proxy? Den Weg ins Internet stellst du bei „Internet-Brücke“ ein")
		}
		return
	}
	defer a.Body.Close()
	h.Set("Content-Type", art)
	n, err := io.Copy(r, io.LimitReader(a.Body, grenze+1))
	if err != nil || n > grenze {
		panic(http.ErrAbortHandler) // Verbindung abbrechen, damit niemand ein halbes Projekt für ganz hält
	}
}

func (w *bruecke) weiter(q *http.Request) (*http.Response, string, error) {
	name, rest, _ := strings.Cut(strings.TrimPrefix(q.URL.EscapedPath(), "/"), "/")
	d, da := dienste[name]
	if !da {
		return nil, "", nein{404, "Diesen Dienst kennt die Brücke nicht. Lade sie auf der Website neu herunter"}
	}
	body, err := io.ReadAll(io.LimitReader(q.Body, 2_000_001))
	if err != nil {
		return nil, "", err
	}
	if len(body) > 2_000_000 {
		return nil, "", nein{413, "Anfrage zu groß"}
	}
	ziel := "https://" + rest
	if q.URL.RawQuery != "" {
		ziel += "?" + q.URL.RawQuery
	}
	for range 4 { // Umleitungen selbst verfolgen und jedes Ziel neu prüfen
		u, err := pruefe(d, q.Method, ziel)
		if err != nil {
			return nil, "", err
		}
		ctx, halt := context.WithTimeout(q.Context(), 2*time.Minute)
		n, err := http.NewRequestWithContext(ctx, q.Method, u.String(), bytes.NewReader(body))
		if err != nil {
			halt()
			return nil, "", nein{400, "Unlesbare Adresse"}
		}
		n.Header.Set("User-Agent", d.absender)
		n.Header.Set("Accept", "*/*")
		if q.Method == http.MethodPost {
			n.Header.Set("Content-Type", d.sendet)
		}
		a, err := w.hole(n)
		if err != nil {
			halt()
			return nil, "", err
		}
		a.Body = mitEnde{a.Body, halt}
		if o := a.Header.Get("Location"); a.StatusCode/100 == 3 && o != "" {
			a.Body.Close()
			v, err := u.Parse(o)
			if err != nil {
				return nil, "", nein{502, "Unlesbare Umleitung"}
			}
			ziel = v.String()
			continue
		}
		if a.StatusCode != 200 {
			a.Body.Close()
			code := 502
			if a.StatusCode == 401 || a.StatusCode == 403 || a.StatusCode == 404 {
				code = a.StatusCode
			}
			return nil, "", nein{code, fmt.Sprintf("Der Server antwortet mit %d", a.StatusCode)}
		}
		art, _, _ := mime.ParseMediaType(a.Header.Get("Content-Type"))
		if !slices.Contains(d.antworten, art) {
			a.Body.Close()
			return nil, "", nein{502, d.falsch}
		}
		return a, art, nil
	}
	return nil, "", nein{502, "Zu viele Umleitungen"}
}

type mitEnde struct {
	io.ReadCloser
	halt func()
}

func (m mitEnde) Close() error { defer m.halt(); return m.ReadCloser.Close() }
