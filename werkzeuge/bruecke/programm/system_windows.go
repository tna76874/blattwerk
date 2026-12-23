package main

import (
	"net/http"
	"net/url"

	"github.com/mattn/go-ieproxy"
)

// systemProxy: Windows-Einstellungen, fest eingetragen, per Skript (PAC) oder automatisch gesucht (WPAD).
func systemProxy(u *url.URL) (*url.URL, error) {
	return ieproxy.GetProxyFunc()(&http.Request{URL: u})
}
