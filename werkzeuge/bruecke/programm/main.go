// Blattwerk-Brücke: kleines Programm für den eigenen Rechner. Es verbindet Blattwerk mit dem Internet, wo der Browser
// allein nicht hinkommt, auch durch einen Schul-Proxy. Was durchgelassen wird, legt je Aufgabe ein Dienst fest (dienste.go).
// Man startet es nur; alle Einstellungen stehen auf der Website unter #/bruecke (einstellungen.go).
// Es ist nur von diesem Rechner aus erreichbar und antwortet nur der eigenen Website.
package main

import (
	"bufio"
	"flag"
	"fmt"
	"net"
	"net/http"
	"os"
	"os/exec"
	"path/filepath"
	"runtime"
	"strings"
	"time"
)

const port = "8765"

// webseiten dürfen die Brücke benutzen: Blattwerk selbst und sein Entwicklungsserver (./dmake dev) auf diesem Rechner.
const webseiten = "https://s.hilberg.eu,http://localhost:5173,http://127.0.0.1:5173"

func main() {
	seite := flag.String("webseite", webseiten, "Website, die die Brücke benutzen darf (mehrere mit Komma)")
	still := flag.Bool("still", false, "die Website nicht von selbst öffnen")
	flag.Parse()
	w := neueBruecke(strings.Split(*seite, ","))
	if d, err := os.UserConfigDir(); err == nil {
		w.wege.datei = filepath.Join(d, "blattwerk-bruecke", "einstellungen.json")
		w.wege.lade()
	}
	einstellungen := w.seiten[0] + "/#/bruecke"
	l, err := net.Listen("tcp", "127.0.0.1:"+port)
	if err != nil {
		ende("Die Blattwerk-Brücke läuft wahrscheinlich schon in einem anderen Fenster (Port " + port + " ist belegt).")
	}
	fmt.Printf("Blattwerk-Brücke %s läuft.\n\nLass dieses Fenster offen. Zum Beenden schließe es.\nAlles Weitere steht auf der Website: %s\n", version, einstellungen)
	if !*still {
		// Wartet auf der Website schon jemand auf die Brücke, geht es dort weiter. Sonst öffnet sich die Einstellungsseite.
		time.AfterFunc(5*time.Second, func() {
			if !w.besucht.Load() {
				oeffne(einstellungen)
			}
		})
	}
	if err := (&http.Server{Handler: w, ReadHeaderTimeout: 10 * time.Second}).Serve(l); err != nil {
		ende(err.Error())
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

// ende zeigt die Meldung und wartet, damit sich das Fenster nach einem Doppelklick nicht sofort schließt.
func ende(t string) {
	fmt.Println("\n" + t + "\n\nWeiter mit Enter.")
	bufio.NewReader(os.Stdin).ReadString('\n')
	os.Exit(1)
}
