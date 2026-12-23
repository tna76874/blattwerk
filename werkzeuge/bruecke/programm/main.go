// Blattwerk-Brücke: kleines Programm für den eigenen Rechner. Es verbindet Blattwerk mit dem Internet, wo der Browser
// allein nicht hinkommt, auch durch einen Schul-Proxy. Was durchgelassen wird, legt je Aufgabe ein Dienst fest (dienste.go).
// Es ist nur von diesem Rechner aus erreichbar, antwortet nur der eigenen Website und speichert nichts.
package main

import (
	"bufio"
	"errors"
	"flag"
	"fmt"
	"io"
	"net"
	"net/http"
	"os"
	"strings"
	"time"

	"golang.org/x/term"
)

const port = "8765"

func main() {
	seite := flag.String("webseite", "https://s.hilberg.eu", "Website, die die Brücke benutzen darf (mehrere mit Komma)")
	proxy := flag.String("proxy", "", "Proxy von Hand, zum Beispiel 10.1.1.1:8080 (sonst gelten die Einstellungen des Systems)")
	flag.Parse()
	w := neueBruecke(strings.Split(*seite, ","))
	fmt.Printf("Blattwerk-Brücke %s\n===================\n", version)
	if *proxy != "" {
		if err := w.wege.vonHand(*proxy); err != nil {
			ende(err.Error())
		}
	}
	l, err := net.Listen("tcp", "127.0.0.1:"+port)
	if err != nil {
		ende("Port " + port + " ist belegt. Wahrscheinlich läuft die Blattwerk-Brücke schon in einem anderen Fenster.")
	}
	fmt.Println("Läuft. Lass dieses Fenster offen und geh zurück zur Website.\nZum Beenden das Fenster schließen.")
	fmt.Println("Internet: " + w.wege.beschreibung())
	fmt.Println("\nNur falls nötig, hier eintippen:  proxy ADRESSE:PORT   oder   proxy aus")
	go eingaben(w.wege, os.Stdin)
	s := &http.Server{Handler: w, ReadHeaderTimeout: 10 * time.Second}
	if err := s.Serve(l); err != nil && !errors.Is(err, http.ErrServerClosed) {
		ende(err.Error())
	}
}

// ende zeigt die Meldung und wartet, damit sich das Fenster nach einem Doppelklick nicht sofort schließt.
func ende(t string) {
	fmt.Println("\n" + t + "\n\nWeiter mit Enter.")
	bufio.NewReader(os.Stdin).ReadString('\n')
	os.Exit(1)
}

// eingaben liest das Fenster: Proxy von Hand und die Anmeldung, wenn der Proxy sie verlangt.
func eingaben(g *wege, ein io.Reader) {
	b := bufio.NewReader(ein)
	for {
		z, err := b.ReadString('\n')
		if err != nil {
			return
		}
		z = strings.TrimSpace(z)
		if host := g.wartetAufAnmeldung(); host != "" && z != "" && !strings.HasPrefix(z, "proxy ") {
			fmt.Print("Passwort (wird nicht angezeigt): ")
			var p string
			if f, ok := ein.(*os.File); ok && term.IsTerminal(int(f.Fd())) {
				x, _ := term.ReadPassword(int(f.Fd()))
				p = string(x)
			} else {
				p, _ = b.ReadString('\n')
			}
			g.anmelden(host, z, strings.TrimRight(p, "\r\n"))
			fmt.Println("\nDanke. Versuche es auf der Website noch einmal. Die Anmeldung gilt, bis du das Fenster schließt.")
			continue
		}
		if a, ok := strings.CutPrefix(z, "proxy "); ok {
			if err := g.vonHand(strings.TrimSpace(a)); err != nil {
				fmt.Println(err)
			} else {
				fmt.Println("Internet: " + g.beschreibung())
			}
		} else if z != "" {
			fmt.Println("Das kenne ich nicht. Möglich sind:  proxy ADRESSE:PORT   oder   proxy aus")
		}
	}
}
