/* Ersetzt proxy.js aus webshims. Luanti kennt damit kein Netz: UDP-Pakete gehen über einen BroadcastChannel an den Tab mit dem
   Treffpunkt, der sie Ende zu Ende verschlüsselt an die Gruppe gibt. TCP gibt es nicht. */
var bwKanal = null;
var bwRaus = [];
var bwWartet = [];
function setProxy(name) {
    bwKanal = new BroadcastChannel(name);
    bwKanal.onmessage = (e) => {
        const m = e.data;
        if (!m || m.a !== "rein") return;
        for (const p of m.l) {
            const link = ProxyLink.ports.get(p[1]);
            if (link && link.onmessage) link.onmessage(p[3], p[0], p[2]);
        }
    };
    bwWartet.splice(0).forEach((f) => f());
}
function setPeers() {}
self.setProxy = setProxy;
self.setPeers = setPeers;
self.assignment = null;
class ProxyLink {
    constructor(port, udp) {
        this.port = port;
        this.udp = udp;
        this.onopen = this.onerror = this.onclose = this.onmessage = null;
        this.index = ProxyLink.links.length;
        ProxyLink.links.push(this);
        if (!udp) return;
        ProxyLink.ports.set(port, this);
        const auf = () => { if (this.onopen) this.onopen(); };
        if (bwKanal) setTimeout(auf, 0); else bwWartet.push(auf);
    }
    connect() { setTimeout(() => { if (this.onclose) this.onclose(); }, 0); }
    send() {}
    sendto(data, ip, port) {
        if (!bwKanal || !this.udp) return;
        if (!bwRaus.length) setTimeout(() => { bwKanal.postMessage({ a: "raus", l: bwRaus }); bwRaus = []; }, 25); // gebündelt, damit wenige große Nachrichten durchs Netz gehen
        bwRaus.push([ip, port, this.port, new Uint8Array(data)]);
    }
    close() {
        if (ProxyLink.ports.get(this.port) === this) ProxyLink.ports.delete(this.port);
        this.onopen = this.onerror = this.onclose = this.onmessage = null;
    }
    static get(index) { return ProxyLink.links[index]; }
}
ProxyLink.links = [null];
ProxyLink.ports = new Map();
self.ProxyLink = ProxyLink;
