'use strict';
/* Das Fenster mit dem Spiel. Es kennt weder Gruppe noch Schlüssel: Pakete, Dateien der Welt und Aufträge kommen vom Tab mit dem Treffpunkt (src/luanti/dienst.ts)
   über einen BroadcastChannel, dessen Name in der Adresse steht. Fehlt der Treffpunkt, ist Schluss. Aufbau: docs/luanti/TECHNIK.md */
const $ = id => document.getElementById(id), kanalname = location.hash.slice(1), DATEIEN = ['map.sqlite', 'players.sqlite', 'mod_storage.sqlite', 'map_meta.txt', 'env_meta.txt', 'force_loaded.txt', 'beds_spawns'];
const kanal = /^luanti-[\w-]{8,40}$/.test(kanalname) ? new BroadcastChannel(kanalname) : null, sag = (m, u) => kanal && kanal.postMessage(m, u);
let phase = 'laedt', geplant = false, puls = 0, start = null, spielBereit = null, schnapp = [], zeilen = [];
/** Handy oder Tablet: Bedient wird mit den Fingern. Bei Laptops mit Touchscreen gilt, womit zuletzt gearbeitet wurde. */
const finger = (navigator.maxTouchPoints || 0) > 0, mobil = finger && (/Android|iPhone|iPad|Mobi/.test(navigator.userAgent) || matchMedia('(pointer: coarse)').matches); document.documentElement.classList.toggle('mobil', mobil);
const zeige = (titel, text, o = {}) => { $('vorn').hidden = false; $('konto').hidden = !o.konto; $('titel').textContent = titel; $('text').textContent = text; $('balken').hidden = !o.balken; $('tasten').hidden = !!o.ohneTasten || mobil; $('tippen').hidden = !!o.ohneTasten || !mobil; $('knoepfe').replaceChildren(...(o.knoepfe || []).map(([t, f]) => { const b = document.createElement('button'); b.className = 'haupt'; b.textContent = t; b.onclick = f; return b; })); };
const was = (t, schlimm) => { $('was').textContent = t; $('was').className = schlimm ? 'schlimm' : ''; };
/** Beendet alles in diesem Fenster. Neu laden ist der einzige Weg, der sicher jeden Faden des Spiels stoppt. */
function ende(grund) { if (phase === 'aus') return; phase = 'aus'; geplant = true; try { sessionStorage.setItem('luanti-ende', grund || 'Das Spiel ist zu Ende.'); } catch { /* dann ohne Text */ } location.replace('./#ende'); location.reload(); }

// ---- Was der Browser können muss
function fehlt() {
  if (!window.WebAssembly || !window.BroadcastChannel || !window.crypto || !crypto.subtle) return 'Dieser Browser ist zu alt oder die Seite wurde ohne https geöffnet.';
  if (!window.OffscreenCanvas || !HTMLCanvasElement.prototype.transferControlToOffscreen) return 'Dieser Browser kann nicht im Hintergrund zeichnen.';
  if (!('Suspending' in WebAssembly)) return 'Diesem Browser fehlt eine Technik, die das Spiel braucht (JSPI).';
  const g = document.createElement('canvas').getContext('webgl2'); if (!g) return 'Dieser Browser oder diese Grafikkarte kann kein WebGL 2.'; g.getExtension('WEBGL_lose_context')?.loseContext();
  if (!finger && !window.matchMedia('(any-pointer: fine)').matches) return 'Das Spiel braucht einen Touchscreen oder Tastatur und Maus.';
  return '';
}
/** Mehrere Rechenkerne gibt es nur auf abgeschotteten Seiten. Schickt der Webserver die Kopfzeilen nicht, hilft ein Service Worker, einmal neu laden genügt. */
async function schotte() {
  if (window.crossOriginIsolated) { try { sessionStorage.removeItem('luanti-neu'); } catch { /* egal */ } return true; } if (!navigator.serviceWorker) return false; let schon = '1'; try { schon = sessionStorage.getItem('luanti-neu') || ''; } catch { /* egal */ }
  if (schon.length >= 2) return false; await navigator.serviceWorker.register('sw.js', { scope: './' }); await navigator.serviceWorker.ready; sessionStorage.setItem('luanti-neu', schon + '1'); geplant = true; location.reload(); return new Promise(() => 0);
}

// ---- Dateien laden, prüfen, aufheben
async function hole() {
  let l; const lager = await caches.open('blattwerk-luanti'); try { const a = await fetch('bau/liste.json', { cache: 'no-cache' }); if (!a.ok) throw new Error(String(a.status)); l = await a.json(); await lager.put('liste', new Response(JSON.stringify(l))); } catch { const a = await lager.match('liste'); if (!a) throw new Error('fehlt'); l = await a.json(); }
  const namen = Object.keys(l), gesamt = namen.reduce((s, n) => s + l[n].groesse, 0); let da = 0; const e = {}, gut = new Set(['liste', ...namen.map(n => 'd-' + l[n].sha256)].map(k => new URL(k, location.href).href.split('#')[0]));
  for (const n of namen) {
    const { groesse, sha256 } = l[n], k = 'd-' + sha256; let b = null; const alt = await lager.match(k); if (alt) { b = new Uint8Array(await alt.arrayBuffer()); da += groesse; if (b.length !== groesse) { b = null; da -= groesse; } }
    if (!b) { const a = await fetch('bau/' + n + '?' + sha256.slice(0, 12)); if (!a.ok || !a.body) throw new Error('fehlt'); b = new Uint8Array(groesse); let i = 0; const r = a.body.getReader(); for (;;) { const { done, value } = await r.read(); if (done) break; if (i + value.length > groesse) throw new Error('groesse'); b.set(value, i); i += value.length; da += value.length; $('balken').value = da / gesamt; $('text').textContent = `Lädt einmalig ${Math.round(gesamt / 1e6)} MB, danach liegt das Spiel in diesem Browser. ${Math.floor(100 * da / gesamt)} %`; }
      const h = [...new Uint8Array(await crypto.subtle.digest('SHA-256', b))].map(x => x.toString(16).padStart(2, '0')).join(''); if (i !== groesse || h !== sha256) throw new Error('pruefsumme'); await lager.put(k, new Response(b)).catch(() => 0); }
    e[n] = b; $('balken').value = da / gesamt;
  }
  for (const q of await lager.keys()) if (!gut.has(q.url.split('#')[0])) await lager.delete(q); return e;
}

// ---- Das Programm
const adresse = (b, art) => URL.createObjectURL(new Blob([b], { type: art })), warte = {}, kommt = n => new Promise(ja => { warte[n] = ja; }), da = (n, x) => { const f = warte[n]; delete warte[n]; if (f) f(x); };
/* Antworten der Mod stehen in der Ausgabe des Programms. Das Merkwort kennt nur diese Seite und die Mod: Niemand kann eine Antwort im Chat vortäuschen. */
const merkwort = [...crypto.getRandomValues(new Uint8Array(16))].map(x => x.toString(16).padStart(2, '0')).join(''), auftrag = x => { const t = Module.stringToNewUTF8(JSON.stringify(x)); Module._bw_auftrag(t); _free(t); };
function gesagt(t) { try { sag({ a: 'gesagt', w: JSON.parse(t) }); } catch { /* unlesbar */ } }
function zeile(t) { const m = t.indexOf('BW1 ' + merkwort + ' '); if (m >= 0) { gesagt(t.slice(m + 5 + merkwort.length)); return; } zeilen.push(t); if (zeilen.length > 400) zeilen.shift(); if (/Server for gameid=/.test(t) && phase === 'spielt') { auftrag({ tu: 'los', merkwort }); sag({ a: 'laeuft' }); } if (location.search === '?protokoll') console.log(t); }
/* Diese Namen ruft das Programm auf. */
Object.assign(window, {
  emloop_ready: () => da('programm'), emloop_fs_ready: () => da('platte'), emloop_fs_failed: t => abbruch(t), emloop_storage_error: t => abbruch(t), emloop_pack_progress: (_n, x) => { $('balken').value = x; }, emloop_pack_installed: n => da('paket ' + n), emloop_terminal_output: (p, n) => { new TextDecoder().decode(HEAPU8.slice(p, p + n)).split('\n').filter(Boolean).forEach(zeile); },
  emloop_worlds_listed() {}, irrlicht_first_frame: () => { $('vorn').hidden = true; passeAn(); $('canvas').focus(); },
  emloop_exited: () => { if (phase === 'spielt' && start?.rolle === 'fern') { setTimeout(() => { if (phase === 'spielt') { sag({ a: 'weg' }); ende('Das Spiel ist zu Ende.'); } }, 1500); return; } /* Hat der Luanti-Server getrennt, sagt der Treffpunkt gleich, wie es weitergeht. */ if (phase === 'spielt' && start?.rolle === 'gast') neu(); else if (phase === 'spielt') { sag({ a: 'weg' }); ende('Das Spiel ist zu Ende.'); } },
  bw_medium: (h, b) => void hebeAuf(h, b),
  bw_gesprochen: t => sag({ a: 'sprich', t }),
  bw_tippen: (x, y, b, h) => { textfeld = b ? [x, y, b, h] : null; if (!b && tippArt === 'feld') tippe(''); pruefeTipp(); },
  bw_datei: (n, b) => { if (DATEIEN.includes(n)) schnapp.push([n, b]); }, bw_schnappschuss_fertig: letzte => { const d = schnapp; schnapp = []; sag({ a: 'stand', d, ende: !!letzte }); },
});
function abbruch(t) { console.error(t, zeilen.slice(-30)); if (phase === 'aus') return; sag({ a: 'weg' }); phase = 'aus'; geplant = true; zeige('Das Spiel ist abgestürzt', 'Es gilt der zuletzt gesicherte Stand. Meist reicht der Arbeitsspeicher nicht: Schließe andere Programme und Tabs und starte das Spiel im Treffpunkt noch einmal.', { ohneTasten: true }); }
async function lade(d) {
  const js = adresse(d['luanti.js'], 'text/javascript'), wasm = adresse(d['luanti.wasm'], 'application/wasm'), melde = `(t => { try { postMessage({ bwZeile: String(t) }); } catch {} })`;
  const W = window.Worker; window.Worker = class extends W { constructor(...a) { super(...a); this.addEventListener('message', e => { if (e.data && e.data.bwZeile !== undefined) zeile(e.data.bwZeile); }); } };
  window.Module = { canvas: $('canvas'), print: zeile, printErr: zeile, setStatus() {}, locateFile: n => n.endsWith('.wasm') ? wasm : n, mainScriptUrlOrBlob: new Blob([`var Module = typeof Module != "undefined" ? Module : {}; Module.print = Module.printErr = ${melde}; importScripts(${JSON.stringify(js)});`], { type: 'text/javascript' }), onAbort: t => abbruch('Abbruch: ' + t) };
  const p = kommt('programm'), s = document.createElement('script'); s.src = js; s.onerror = () => abbruch('luanti.js'); document.head.append(s); await p; const platte = kommt('platte'); Module._emloop_init_fs(0); await platte; await packeAus('welt', d['welt.pack']);
}
function packeAus(n, b) { const p = kommt('paket ' + n), z = _malloc(b.length); HEAPU8.set(b, z); const t = Module.stringToNewUTF8(n); Module._emloop_install_pack(t, z, b.length); _free(t); return p; }
/* Medien eines gewöhnlichen Luanti-Servers, damit sie beim nächsten Mal nicht wieder übers Netz müssen. Ob sie stimmen, prüft das Programm an der Prüfsumme. */
const FERN = 'blattwerk-luanti-fern', ablageort = () => new URL(`fern/${encodeURIComponent(start.ablage)}/`, location.href).href.split('#')[0];
async function hebeAuf(h, b) { if (start?.rolle !== 'fern' || !/^[0-9a-f]{40}$/.test(h)) return; try { await (await caches.open(FERN)).put(ablageort() + h, new Response(b)); } catch { /* kein Platz */ } }
async function holeMedien() {
  const l = await caches.open(FERN), ort = ablageort(), alle = (await l.keys()).filter(q => q.url.startsWith(ort)); let teil = [], n = 0, summe = 0, nr = 0; const los = async () => { if (teil.length) await packeAus('medien' + nr++, tar(teil)); teil = []; n = 0; };
  for (const q of alle) { const h = q.url.slice(ort.length), a = /^[0-9a-f]{40}$/.test(h) && await l.match(q); if (!a) continue; const b = new Uint8Array(await a.arrayBuffer()); summe += b.length; if (summe > 200e6) { for (const x of alle) await l.delete(x); break; } teil.push(['luanti/cache/media/' + h, b]); n += b.length; if (n > 8e6) await los(); } await los();
}
/** Eine einfache Archivdatei (tar) mit den Dateien der Welt. */
function tar(l) {
  const T = new TextEncoder(), teile = [], N = 512; for (const [n, b] of l) { const k = new Uint8Array(N), s = (o, t) => k.set(T.encode(t), o); s(0, n); s(100, '0000644\0'); s(108, '0000000\0'); s(116, '0000000\0'); s(124, b.length.toString(8).padStart(11, '0') + '\0'); s(136, '00000000000\0'); s(148, '        '); s(156, '0'); s(257, 'ustar\x0000'); s(148, k.reduce((x, y) => x + y, 0).toString(8).padStart(6, '0') + '\0 '); teile.push(k, b, new Uint8Array((N - b.length % N) % N)); }
  teile.push(new Uint8Array(2 * N)); const e = new Uint8Array(teile.reduce((x, y) => x + y.length, 0)); let i = 0; for (const t of teile) { e.set(t, i); i += t.length; } return e;
}
/** Knöpfe fürs Handy, neben der Leiste mit den Blöcken statt darauf. position: Ecke des Bildschirms, offset: in Knopfgrößen. Alles Übrige steckt hinter den drei Punkten. Hochkant reicht die Blockleiste über die ganze Breite, dann sitzen sie eine Reihe höher. */
const KNOEPFE = hoch => JSON.stringify({ version: 1, layout: Object.fromEntries([['inventory', 0, 1, .75, -.6], ['sneak', 1, 1, -.8, -.6], ['jump', 1, 1, -.8, -1.8], ['fly', 1, 1, -.8, -3], ['overflow', 1, 0, -.8, .7]].map(([n, x, y, a, b]) => [n, { position_x: x, position_y: y, offset_x: a, offset_y: hoch && y ? b - 1 : b }])) });
/** Einstellungen fürs Programm. Sparsam genug für einfache Schulgeräte, ohne Verbindung nach draußen, ohne fremden Programmtext. */
function einstellungen(m) {
  const e = m.einst || {}, wahr = x => x ? 'true' : 'false', t = m.modus, stark = (navigator.hardwareConcurrency || 2) > 4 && (navigator.deviceMemory || 4) >= 8 && !mobil, m1 = m.rolle === 'fuehrt'; return {
    language: 'de', name: m.konto ? m.konto.name : m.name, bw_fremd: wahr(m.rolle === 'fern'), bw_befehle: wahr(m.rolle === 'fern' && m.befehle), blattwerk_leitung: (m.leitung || []).filter(n => /^[a-z0-9-]{1,20}$/.test(n)).join(' '), font_path: '/luanti/fonts/AtkinsonHyperlegible-Regular.ttf', font_path_bold: '/luanti/fonts/AtkinsonHyperlegible-Bold.ttf', font_path_italic: '/luanti/fonts/AtkinsonHyperlegible-Regular.ttf', font_path_bold_italic: '/luanti/fonts/AtkinsonHyperlegible-Bold.ttf', fallback_font_path: '/luanti/fonts/Arimo-Regular.ttf', font_size: '18', selectionbox_color: '(255,200,61)', selectionbox_width: '4', crosshair_color: '(255,255,255)', crosshair_alpha: '230', enable_ipv6: 'false', ipv6_server: 'false', bind_address: '0.0.0.0', server_announce: 'false', serverlist_url: '', contentdb_url: '', update_last_checked: 'disabled', enable_remote_media_server: 'false', enable_client_modding: 'false', csm_restriction_flags: '63', 'secure.enable_security': 'true', 'secure.trusted_mods': '', 'secure.http_mods': '', enable_mod_channels: 'false', enable_local_map_saving: 'false', enable_rollback_recording: 'false',
    /* Beim Bauen bleibt es Tag: Eine Schulstunde wäre sonst zur Hälfte Nacht. */ time_speed: e.art === 'abenteuer' ? '48' : '0', world_start_time: '10000', creative_mode: wahr(e.art !== 'abenteuer'), enable_damage: wahr(e.art === 'abenteuer'), enable_pvp: 'false', enable_fire: 'false', enable_tnt: 'false', mg_name: e.land === 'flach' ? 'flat' : 'v7', fixed_map_seed: String(e.saat || '1'), mapgen_limit: '256', max_users: '45', default_privs: 'interact, shout' + (e.art !== 'abenteuer' ? ', fly, fast, home' : ', home'), default_password: '', disallow_empty_password: 'false', strict_protocol_version_checking: 'true', static_spawnpoint: '', motd: '', show_statusline_on_connect: 'false',
    ...(t ? { blattwerk_modus: t.id, blattwerk_frage: t.frage, blattwerk_titel: t.titel, blattwerk_bloecke: t.bloecke.join(' '), blattwerk_ort: wahr(t.ort), blattwerk_plaetze: t.plaetze.map(p => p.join(',')).join(' '), mg_flags: 'nocaves,nodungeons,light,decorations,biomes,noores' } : {}),
    server_map_save_interval: '5.3', sqlite_synchronous: '0', num_emerge_threads: '1', max_block_send_distance: '5', max_block_generate_distance: '5', max_simultaneous_block_sends_per_client: '16', active_block_range: '2', active_object_send_range_blocks: '4', client_mapblock_limit: '3000', dedicated_server_step: '0.1', chat_message_max_size: '200',
    viewing_range: stark ? '80' : mobil ? '40' : '50', fps_max: m1 && !stark ? '25' : stark ? '45' : '30', fps_max_unfocused: '10', enable_shaders: 'true', smooth_lighting: wahr(stark), leaves_style: 'simple', enable_clouds: wahr(stark), enable_particles: wahr(stark), enable_dynamic_shadows: 'false', enable_waving_water: 'false', enable_post_processing: 'false', antialiasing: 'none', texture_min_size: '32', undersampling: '1', video_driver: 'ogles2', touch_controls: mobil ? 'true' : finger ? 'auto' : 'false', ...(mobil ? { display_density_factor: String(dichte() / (devicePixelRatio || 1)), autojump: 'true', touchscreen_sensitivity: '0.25', touch_long_tap_delay: '500', fixed_virtual_joystick: 'false', virtual_joystick_triggers_aux1: 'false', hud_scaling: Math.min(innerWidth, innerHeight) < 500 ? '0.85' : '1', font_size: Math.min(innerWidth, innerHeight) < 500 ? '12' : '16', chat_font_size: '14', touch_layout: KNOEPFE(innerHeight > innerWidth) } : {}), menu_clouds: 'false', main_menu_script: '', show_debug: 'false', keymap_console: '', keymap_cmd: '', enable_console: 'false', debug_log_level: 'action', screen_w: '800', screen_h: '600', no_mtg_notification: 'true', no_keycode_migration_warning: 'true',
  };
}
async function beginne(m) {
  if (phase !== 'bereit') return; phase = 'startet'; start = m; zeige('Gleich geht es los', m.rolle === 'fuehrt' ? 'Die Welt startet bei dir …' : m.rolle === 'fern' ? `Verbinde mit „${m.titel}“ … Beim ersten Mal lädt das Spiel auch dessen Blöcke und Klänge.` : 'Verbinde mit der Welt …', { balken: true }); if (!/^[a-z0-9-]{1,20}$/.test(m.name)) return abbruch('Name'); if (m.rolle === 'fern' && !/^[A-Za-z0-9_-]{1,20}$/.test(m.konto?.name)) return abbruch('Konto'); if (m.modus?.id) { $('bild').src = `bild/${m.modus.id}.svg`; $('titel').textContent = m.modus.titel; }
  const T = new TextEncoder(), w = 'luanti/worlds/welt/', argumente = ['./luanti', '--go', '--name', m.konto ? m.konto.name : m.name, '--port', String(m.port)];
  if (m.rolle === 'fuehrt') { const l = (m.dateien || []).filter(([n, b]) => DATEIEN.includes(n) && b instanceof Uint8Array && b.length), e = m.einst || {}; l.push(['world.mt', T.encode(`gameid = minetest\nworld_name = Welt\nbackend = sqlite3\nplayer_backend = sqlite3\nauth_backend = sqlite3\nmod_storage_backend = sqlite3\ncreative_mode = ${e.art !== 'abenteuer'}\nenable_damage = ${e.art === 'abenteuer'}\nserver_announce = false\n`)]); await packeAus('stand', tar(l.map(([n, b]) => [w + n, b]))); argumente.push('--world', '/luanti/worlds/welt'); }
  else argumente.push('--address', m.ip);
  if (m.rolle === 'fern') { await holeMedien().catch(e => console.warn(e)); await packeAus('konto', tar([['luanti/konto', T.encode(m.konto.pw + '\n')]])); argumente.push('--password-file', '/luanti/konto'); } // Argumente stehen im Protokoll, deshalb kommt das Passwort aus einer Datei. Es gibt sie nur im Arbeitsspeicher.
  const conf = Object.entries(einstellungen(m)).map(([k, v]) => `${k} = ${v}\n`).join(''), leer = Module.stringToNewUTF8(''), c = Module.stringToNewUTF8(conf); Module._emloop_set_conf(leer, c); _free(leer); _free(c); namen([['127.0.0.1', m.name]]);
  Module._emsocket_init(); const k = Module.stringToNewUTF8(kanalname), o = Module.stringToNewUTF8(''); Module._emsocket_set_proxy(k, o); passeAn(true); phase = 'spielt'; drehe(); $('chat').hidden = !mobil; void wach(); $('verwalten').hidden = !m.leitet; $('roboter').hidden = !m.robo; const v = _malloc((argumente.length + 1) * 4), feld = new Uint32Array(HEAPU8.buffer, v, argumente.length + 1); argumente.forEach((a, i) => { feld[i] = Module.stringToNewUTF8(a); }); feld[argumente.length] = 0; Module._emloop_invoke_main(argumente.length, v); zeigeChat(m.chat);
}
/** Zeilen aus dem Chat der Gruppe, nur auf diesem Bildschirm. */
function zeigeChat(l) { if (phase === 'spielt' && Array.isArray(l)) for (const x of l) { const t = Module.stringToNewUTF8(String(x).slice(0, 400)); Module._bw_zeige_chat(t); _free(t); } }
function namen(l) { const t = Module.stringToNewUTF8(l.filter(x => /^[\d.]{7,15}$/.test(x[0]) && /^[a-z0-9-]{1,20}$/.test(x[1])).map(x => x.join(' ')).join('\n')); Module._bw_setze_namen(t); _free(t); }
/** In neuer Rolle weiter: Das Programm lässt sich nicht umstellen, also Seite neu laden. Die Dateien liegen schon im Browser. */
function neu() { if (phase === 'aus') return; phase = 'aus'; geplant = true; location.reload(); }
/** Bildpunkte je CSS-Pixel. Das Spiel fragt selbst nach devicePixelRatio und misst Knöpfe und Schrift daran; display_density_factor rechnet das auf unser gröberes Bild um. Unter 0,5 nimmt Luanti ihn nicht an, deshalb die zweite Grenze. */
const dichte = () => { const d = devicePixelRatio || 1; return Math.min(d, Math.max(1.5, d / 2)); };
function passeAn(immer) { const c = $('canvas'), rb = $('robo').hidden ? 0 : $('robo').offsetWidth, x = innerWidth - (rb < innerWidth ? rb : 0), y = innerHeight - $('leiste').offsetHeight, d = dichte(); drehe(); c.style.setProperty('width', x + 'px', 'important'); c.style.setProperty('height', y + 'px', 'important'); if (window.Module?._irrlicht_resize && (immer || phase === 'spielt')) Module._irrlicht_resize(Math.floor(x * d), Math.floor(y * d), d); }

// ---- Aufträge vom Treffpunkt
function hoere(m) {
  puls = performance.now(); if (!m || typeof m !== 'object') return; if (m.a === 'puls') sag({ a: 'puls' }); else if (m.a === 'start') void beginne(m).catch(e => abbruch(e)); else if (m.a === 'meldung') { was(m.t, m.schlimm); if (phase !== 'spielt' && phase !== 'laedt') $('text').textContent = m.t; }
  else if (m.a === 'chat') zeigeChat(m.l); else if (m.a === 'namen' && phase === 'spielt') namen(m.l); else if (m.a === 'auftrag' && phase === 'spielt' && start?.rolle === 'fuehrt') { auftrag(m.x); } else if (m.a === 'antwort') { stand = m.z || stand; const f = wartet.get(m.nr); wartet.delete(m.nr); if (f) f(m.w); } else if (m.a === 'robo') zeigeRobo(m.auf); else if (m.a === 'sichern') { if (phase === 'spielt') Module._bw_sichern(); } else if (m.a === 'schluss') { zeige('Einen Moment', 'Die Welt wird gesichert …', { ohneTasten: true }); document.exitPointerLock?.(); if (phase === 'spielt') Module._emloop_request_exit(); else sag({ a: 'stand', d: [], ende: true }); phase = 'schluss'; }
  else if (m.a === 'anmelden') { if (phase === 'bereit') { zeige(m.warte ? 'Gleich geht es los' : 'Anmelden', m.t, { ohneTasten: true, balken: m.warte, konto: !m.warte, knoepfe: !m.warte && m.name ? [['Noch einmal versuchen', () => { sag({ a: 'konto', x: null }); zeige('Gleich geht es los', 'Verbinde mit dem Luanti-Server …', { balken: true }); }]] : [] }); if (!m.warte) { $('kname').value = m.name || ''; $('kpw').value = ''; $(m.name ? 'kpw' : 'kname').focus(); } } }
  else if (m.a === 'warte') { if (phase === 'bereit') zeige('Gleich geht es los', m.t, { ohneTasten: false, knoepfe: [['Trotzdem hier starten', () => { sag({ a: 'hier' }); zeige('Gleich geht es los', 'Hole die Welt …', { balken: true }); }]] }); } else if (m.a === 'neu') neu(); else if (m.a === 'ende') ende(m.grund);
}

// ---- Verwalten: nur bei der Lehrkraft. Entschieden wird im Treffpunkt, hier ist nur das Bild (verwaltung.js).
let stand = null, tafel = null, anrufe = 0; const wartet = new Map(), frag = (was, x) => new Promise(ja => { const nr = ++anrufe; wartet.set(nr, ja); sag({ a: 'verwalte', nr, was, x }); setTimeout(() => { if (wartet.delete(nr)) ja({ ok: false, t: 'Der Treffpunkt antwortet nicht.' }); }, 15000); });
async function verwalte(an) {
  if (!an) { tafel?.zu(); tafel = null; $('amt').hidden = true; $('canvas').focus(); return; } if (tafel || phase !== 'spielt' || !start?.leitet) return; if (document.pointerLockElement) frei?.();
  await frag('stand'); if (!stand || tafel) return; const { baue } = await import('./verwaltung.js'); tafel = baue({ tu: x => frag('auftrag', x), ordnung: x => frag('ordnung', x), chat: x => frag('chat', x), auszeit: (n, z) => frag('auszeit', { n, z }), stand: () => stand }); $('amtsblatt').replaceChildren(tafel.el); $('amt').hidden = false; $('amtzu').focus();
}
/* Solange die Verwaltung offen ist, bekommt das Spiel keine Tasten. Diese Zeilen stehen vor dem Programm, also hören sie zuerst. */
for (const n of ['keydown', 'keyup', 'keypress']) addEventListener(n, e => { if (n === 'keydown' && e.code === 'F10' && phase === 'spielt' && start?.leitet) { e.preventDefault(); e.stopImmediatePropagation(); void verwalte(!tafel); return; } if (e.target?.closest?.('#tipp')) { e.stopImmediatePropagation(); return; } if (!tafel) return; if (n === 'keydown' && e.code === 'Escape' && e.isTrusted) { e.preventDefault(); e.stopImmediatePropagation(); void verwalte(false); return; } if (!e.isTrusted) return; if (e.key === 'Enter' && e.target?.tagName === 'INPUT') { if (n === 'keydown') e.target.onkeydown?.(e); e.preventDefault(); } e.stopImmediatePropagation(); }, true);
$('konto').onsubmit = e => { e.preventDefault(); sag({ a: 'konto', x: { name: $('kname').value.trim(), pw: $('kpw').value } }); zeige('Gleich geht es los', 'Verbinde mit dem Luanti-Server …', { balken: true }); };
$('verwalten').onclick = () => void verwalte(!tafel); $('amtzu').onclick = () => void verwalte(false);

// ---- Bauroboter: Der Editor (luanti/editor.html) sitzt in einem Rahmen rechts, das Spiel rückt nach links. Öffnen und Schließen entscheidet die Welt (mod/roboter.lua), damit auch die Maus frei wird.
const robo = $('robo'), fragRobo = x => new Promise(ja => { const nr = ++anrufe; wartet.set(nr, ja); sag({ a: 'robo', nr, x }); setTimeout(() => { if (wartet.delete(nr)) ja({ ok: false, t: 'Der Treffpunkt antwortet nicht.' }); }, 15000); });
function zeigeRobo(an) {
  if (phase !== 'spielt' || robo.hidden === !an) return; if (an && !robo.src) robo.src = 'editor.html'; robo.hidden = !an; robo.style.width = (innerWidth < 900 ? innerWidth : Math.round(Math.max(500, Math.min(innerWidth * .5, 820)))) + 'px'; passeAn(); robo.contentWindow?.postMessage({ a: 'offen', an }, location.origin); if (an) setTimeout(() => robo.focus(), 200); else $('canvas').focus();
}
async function schalteRobo() { if (!robo.hidden) { zeigeRobo(false); await fragRobo({ was: 'zu' }); return; } const a = await fragRobo({ was: 'auf' }); if (!a.ok) zeigeChat([a.t]); }
addEventListener('message', async e => { if (e.source !== robo.contentWindow || e.origin !== location.origin || !e.data) return; const m = e.data; if (m.a === 'zu') { if (!robo.hidden) void schalteRobo(); } else if (m.a === 'da') robo.contentWindow.postMessage({ a: 'offen', an: !robo.hidden }, location.origin); else if (m.a === 'frag') { const w = await fragRobo(m.x); robo.contentWindow.postMessage({ a: 'antwort', nr: m.nr, w }, location.origin); } });
$('roboter').onclick = () => void schalteRobo(); addEventListener('keydown', e => { if (e.code !== 'F9' || phase !== 'spielt' || !start?.robo || tafel) return; e.preventDefault(); e.stopImmediatePropagation(); void schalteRobo(); }, true);

// ---- Handy und Tablet
/* Der Browser macht aus jedem Antippen nachträglich einen Mausklick. Den darf das Spiel nicht sehen, sonst baut es doppelt. */
for (const n of ['touchstart', 'touchend', 'touchmove']) $('canvas').addEventListener(n, e => { if (e.cancelable) e.preventDefault(); if (n === 'touchstart' && document.activeElement !== $('canvas')) $('canvas').focus(); }, { passive: false });
let hochkant = false, wache = null; function drehe() { $('dreh').hidden = !(mobil && !hochkant && phase === 'spielt' && innerHeight > innerWidth && innerWidth < 700 && robo.hidden && !tafel); }
$('hochkant').onclick = () => { hochkant = true; drehe(); };
/** Geht der Bildschirm aus, bricht die Verbindung ab. */
async function wach() { if (!mobil || phase !== 'spielt' || document.hidden) return; try { wache = await navigator.wakeLock?.request('screen'); } catch { wache = null; } } document.addEventListener('visibilitychange', () => void wach());
/* Eine eigene Zeile zum Schreiben, denn die Bildschirmtastatur gibt es nur zu Feldern der Seite. feld: Was man tippt, geht in das Textfeld im Spiel. chat: an die Gruppe. */
let tippArt = '', tippWar = ''; const tf = $('tippfeld'), druecke = (key, code, nr, z) => { const o = { key, code, keyCode: nr, which: nr, bubbles: true, cancelable: true }; dispatchEvent(new KeyboardEvent('keydown', o)); if (z) dispatchEvent(new KeyboardEvent('keypress', { ...o, keyCode: z, which: z, charCode: z })); dispatchEvent(new KeyboardEvent('keyup', o)); }, zurueck = () => druecke('Backspace', 'Backspace', 8);
function tippe(art) { if (art === tippArt) return; tippArt = art; tippWar = tf.value = ''; $('tipp').hidden = !art; $('tippweg').hidden = art !== 'feld'; $('tippok').textContent = art === 'chat' ? 'Senden' : 'Fertig'; tf.placeholder = art === 'chat' ? 'Schreib an die Gruppe' : 'Hier tippen'; if (art) tf.focus(); else if (document.activeElement === tf) { tf.blur(); $('canvas').focus(); } }
tf.oninput = () => { if (tippArt !== 'feld') return; const a = [...tippWar], b = [...tf.value]; let i = 0; while (i < a.length && a[i] === b[i]) i++; for (let k = a.length; k > i; k--) zurueck(); for (const z of b.slice(i)) druecke(z, 'Unidentified', 0, z.codePointAt(0)); tippWar = tf.value; };
/* Hat ein Textfeld im Spiel den Fokus, meldet das Programm, wo es liegt. Die Zeile kommt erst, wenn jemand es antippt: Beim Öffnen des Rucksacks hat die Suche den Fokus von selbst. */
let textfeld = null, getippt = null; function pruefeTipp() { if (!textfeld || !getippt || phase !== 'spielt' || performance.now() - getippt.zeit > 3000) return; const d = dichte(), x = getippt.x * d, y = getippt.y * d, [a, b, c, e] = textfeld; if (x < a - 6 || y < b - 6 || x > a + c + 6 || y > b + e + 6) return; getippt = null; tippe('feld'); }
$('canvas').addEventListener('touchend', e => { const t = e.changedTouches[0], r = $('canvas').getBoundingClientRect(); getippt = { x: t.clientX - r.left, y: t.clientY - r.top, zeit: performance.now() }; pruefeTipp(); });
$('tippweg').onclick = () => { if (tf.value) { tf.value = [...tf.value].slice(0, -1).join(''); tf.oninput(); } else zurueck(); tf.focus(); };
$('tipp').onsubmit = e => { e.preventDefault(); const t = tf.value.trim(), chat = tippArt === 'chat'; tippe(''); if (chat && t) sag({ a: 'sprich', t }); }; $('chat').onclick = () => tippe(tippArt === 'chat' ? '' : 'chat');

// ---- Tasten und Maus
const HALT = new Set(['F1', 'F2', 'F3', 'F4', 'F5', 'F6', 'F7', 'F8', 'F9', 'F10', 'F12', 'Tab', 'Backspace', 'ArrowUp', 'ArrowDown', 'ArrowLeft', 'ArrowRight', 'Space']); let zuletztEsc = 0, zuletztFrei = 0;
document.addEventListener('keydown', e => { if (phase === 'spielt' && e.target?.tagName !== 'BUTTON' && HALT.has(e.code)) e.preventDefault(); }); addEventListener('resize', () => passeAn());
/* Bei gefangener Maus schluckt der Browser das erste Esc. Das Spiel bekommt es deshalb von hier. */
const frei = document.exitPointerLock?.bind(document); if (frei) document.exitPointerLock = () => { if (document.pointerLockElement) zuletztFrei = performance.now(); frei(); };
addEventListener('keydown', e => { if (e.code !== 'Escape' || !e.isTrusted) return; const j = performance.now(); if (j - zuletztEsc < 250) { e.preventDefault(); e.stopImmediatePropagation(); } zuletztEsc = j; }, true);
document.addEventListener('pointerlockchange', () => { const j = performance.now(); if (document.pointerLockElement || phase !== 'spielt' || j - zuletztFrei < 250 || j - zuletztEsc < 250) return; zuletztEsc = j; const o = { key: 'Escape', code: 'Escape', keyCode: 27, which: 27, bubbles: true, cancelable: true }; dispatchEvent(new KeyboardEvent('keydown', o)); setTimeout(() => dispatchEvent(new KeyboardEvent('keyup', o)), 30); });
$('canvas').oncontextmenu = e => e.preventDefault(); $('voll').hidden = !document.fullscreenEnabled; $('voll').onclick = () => { void (document.fullscreenElement ? document.exitFullscreen() : document.documentElement.requestFullscreen().then(() => mobil && screen.orientation?.lock?.('landscape'))).catch(() => 0); $('canvas').focus(); };
$('schluss').onclick = () => { if (phase === 'spielt' || phase === 'startet' || phase === 'bereit') { sag({ a: 'beenden' }); was('Beende …'); } else ende(''); };
addEventListener('beforeunload', e => { if (!geplant && phase === 'spielt' && start?.rolle === 'fuehrt') e.preventDefault(); }); addEventListener('pagehide', () => { if (!geplant) sag({ a: 'weg' }); });

// ---- Los
(async () => {
  const schluss = kanalname === 'ende'; if (schluss || !kanal) { let t = ''; try { t = sessionStorage.getItem('luanti-ende') || ''; sessionStorage.removeItem('luanti-ende'); } catch { /* egal */ } $('leiste').hidden = true; zeige(schluss ? 'Bis zum nächsten Mal!' : 'Luanti', (t || (schluss ? 'Das Spiel ist zu Ende.' : 'Das Spiel startest du im Treffpunkt deiner Gruppe.')) + (schluss ? ' Du kannst dieses Fenster schließen.' : ''), { ohneTasten: true, knoepfe: schluss ? [['Fenster schließen', () => window.close()]] : [] }); return; }
  const nein = t => { phase = 'aus'; geplant = true; sag({ a: 'weg' }); zeige('Hier läuft das Spiel nicht', t, { ohneTasten: true }); };
  zeige('Gleich geht es los', 'Das Spiel lädt …', { balken: true }); const f = fehlt(); if (f) return nein(f + (/iPhone|iPad/.test(navigator.userAgent) || navigator.platform === 'MacIntel' && finger ? ' Auf iPad und iPhone geht es ab iPadOS 27 und iOS 27.' : ' Nimm einen aktuellen Chrome oder Edge.')); try { if (!await schotte()) return nein('Diese Website gibt dem Spiel nicht genug Rechte. Nimm einen aktuellen Chrome oder Edge und kein privates Fenster.'); } catch { return nein('Dieser Browser lässt das Spiel nicht zu. Vielleicht ist es ein privates Fenster.'); }
  kanal.onmessage = e => hoere(e.data); puls = performance.now(); setInterval(() => { if (phase !== 'aus' && performance.now() - puls > 15000) ende('Der Tab mit dem Treffpunkt ist zu oder schläft. Öffne das Spiel dort noch einmal.'); }, 2000);
  let d; try { d = await hole(); } catch (e) { return nein(String(e.message) === 'fehlt' ? 'Diese Website enthält das Spiel nicht, oder du bist offline.' : 'Das Spiel ließ sich nicht vollständig laden. Versuche es noch einmal.'); }
  zeige('Gleich geht es los', 'Packe das Spiel aus …', { balken: true }); await lade(d); if (phase !== 'laedt') return; phase = 'bereit'; $('text').textContent = 'Suche die Welt …'; sag({ a: 'bereit', mobil });
})().catch(e => abbruch(e));
