// Blattwerk-Brücke: kleines Programm für den eigenen Rechner. Es verbindet Blattwerk mit dem Internet, wo der Browser
// allein nicht hinkommt, auch durch einen Schul-Proxy. Was durchgelassen wird, legt je Aufgabe ein Dienst fest (dienste.go).
// Man startet es nur, ein Fenster zeigt, dass es läuft (fenster.go); alle Einstellungen stehen auf der Website unter #/bruecke (einstellungen.go).
// Es ist nur von diesem Rechner aus erreichbar und antwortet nur der eigenen Website. Einzige Ausnahme: Wer im Klassennetz
// einen Raum öffnet (raum.go), ist so lange für andere Brücken im lokalen Netz erreichbar.
package main

import (
	"errors"
	"flag"
	"fmt"
	"net"
	"net/http"
	"os"
	"os/exec"
	"path/filepath"
	"runtime"
	"strconv"
	"strings"
	"time"
)

// webseiten dürfen die Brücke benutzen: Blattwerk selbst und sein Entwicklungsserver (./dmake dev) auf diesem Rechner.
const webseiten = "https://s.hilberg.eu,http://localhost:5173,http://127.0.0.1:5173"

func main() {
	seite := flag.String("webseite", webseiten, "Website, die die Brücke benutzen darf (mehrere mit Komma)")
	still := flag.Bool("still", false, "die Website nicht von selbst öffnen")
	anschluss := flag.Int("port", 8765, "Port auf diesem Rechner (die Website erwartet 8765)")
	flag.Parse()
	port := strconv.Itoa(*anschluss)
	w := neueBruecke(strings.Split(*seite, ","))
	if d, err := os.UserConfigDir(); err == nil {
		w.wege.datei = filepath.Join(d, "blattwerk-bruecke", "einstellungen.json")
		w.wege.lade()
	}
	einstellungen := w.seiten[0] + "/#/bruecke"
	konsole := inKonsole()
	l, err := net.Listen("tcp", "127.0.0.1:"+port)
	if err != nil {
		melde("Die Blattwerk-Brücke läuft wahrscheinlich schon in einem anderen Fenster (Port " + port + " ist belegt).")
		os.Exit(1)
	}
	if !konsole && !*still && !hatDialog() {
		l.Close() // das Terminalfenster startet die Brücke selbst
		if imTerminal() {
			return
		}
		if l, err = net.Listen("tcp", "127.0.0.1:"+port); err != nil {
			os.Exit(1)
		}
	}
	text := fmt.Sprintf("Die Blattwerk-Brücke %s läuft.\n\nLass dieses Fenster offen, solange du sie brauchst. Schließt du es, ist die Brücke aus.\n\nAlles Weitere steht auf der Website:\n%s", version, einstellungen)
	if konsole {
		setzeTitel(titel + " läuft")
		fmt.Printf("%s\n\n%s: dieses Fenster schließen oder Strg+C drücken.\n", text, knopf)
	} else if !*still {
		go func() {
			if zeige(w.lauf, dialoge(runtime.GOOS, text, knopf)) == nil {
				w.beende()
			}
		}()
	}
	if !*still {
		// Wartet auf der Website schon jemand auf die Brücke, geht es dort weiter. Sonst öffnet sich die Einstellungsseite.
		time.AfterFunc(5*time.Second, func() {
			if !w.besucht.Load() && w.lauf.Err() == nil {
				oeffne(einstellungen)
			}
		})
	}
	srv := &http.Server{Handler: w, ReadHeaderTimeout: 10 * time.Second}
	go func() {
		<-w.lauf.Done()
		time.Sleep(400 * time.Millisecond) // die Antwort an die Website noch ausliefern, das Dialogfenster schließen
		srv.Close()
	}()
	if err := srv.Serve(l); err != nil && !errors.Is(err, http.ErrServerClosed) {
		melde(err.Error())
		os.Exit(1)
	}
}

func oeffne(adresse string) {
	switch runtime.GOOS {
	case "windows":
		exec.Command("rundll32", "url.dll,FileProtocolHandler", adresse).Start()
	case "darwin":
		exec.Command("open", adresse).Start()
	default:
		exec.Command("xdg-open", adresse).Start()
	}
}
