-- Ein kleiner Staat: Geld, Ämter, Wahlen, Gesetze, Gericht, Land. Eingeschaltet und beaufsichtigt von der Lehrkraft (ordnung.staat).
-- Alles, was jemand tut, wird hier geprüft, nie nur in der Anzeige. Wahlen sind geheim: Gespeichert wird, wer gewählt hat, nicht wen.
local LEITUNG = "lehrkraft"
local lager = core.get_mod_storage()
local W = bw_welten
local S = {an = false, form = "demokratie", start = 50, monat = 5}
bw_staat = S

S.FORMEN = {demokratie = "Demokratie: Das Volk wählt den Rat, der Rat wählt Regierung und Gericht.", los = "Losverfahren: Der Rat wird ausgelost.", direkt = "Direkte Demokratie: Über Gesetze stimmen alle ab.", allein = "Alleinherrschaft: Eine Person entscheidet alles."}
S.GRUNDRECHTE = {"Alle dürfen ihre Meinung sagen.", "Alle Stimmen zählen gleich, und Wahlen sind geheim.", "Niemand wird bestraft, ohne gehört zu werden.", "Was jemandem gehört, ist geschützt.", "Vor dem Gesetz sind alle gleich."}
local REGELN = {steuer = {"Steuer auf Zahlungen in Prozent", 0, 50}, grund = {"Grundbetrag je Monat für alle in Taler", 0, 20}, gehalt = {"Gehalt je Monat für Ämter in Taler", 0, 30}, land = {"Preis für ein Grundstück in Taler", 0, 200}, gemeinde = {"Alle dürfen auf Gemeindeland bauen (1 ja, 0 nein)", 0, 1}}
local REIHE = {"steuer", "grund", "gehalt", "land", "gemeinde"}
local AMT = {rat = "Rat", regierung = "Regierung", gericht = "Gericht"}

local d -- der ganze Zustand
local function frisch() return {konto = {}, kasse = 500, rat = {}, regierung = "", gericht = "", regel = {steuer = 10, grund = 5, gehalt = 5, land = 30, gemeinde = 0}, gesetze = {}, antraege = {}, klagen = {}, arbeit = {}, markt = {}, land = {}, chronik = {}, nr = 0, monat = 0} end
local function lade() local t = lager:get_string("staat"); d = t ~= "" and core.parse_json(t) or frisch(); for k, v in pairs(frisch()) do if d[k] == nil then d[k] = v end end
	-- Leere Listen kommen aus dem Speicher als nichts zurück.
	for k, v in pairs(frisch().regel) do if d.regel[k] == nil then d.regel[k] = v end end
	for _, a in ipairs(d.antraege) do a.hat = a.hat or {}; a.fuer = a.fuer or {} end
	for _, x in pairs(d.land) do x.mit = x.mit or {} end
	if d.wahl then for _, k in ipairs({"kand", "zahl", "hat"}) do d.wahl[k] = d.wahl[k] or {} end end
end
S.lade = lade
lade()
local dirty = false
local function sichere() if dirty then lager:set_string("staat", core.write_json(d)); dirty = false end end

local function da() local l = {}; for _, s in ipairs(core.get_connected_players()) do local n = s:get_player_name(); if n ~= LEITUNG then table.insert(l, n) end end; table.sort(l); return l end
local function hat(l, n) for i, x in ipairs(l or {}) do if x == n then return i end end end
local function N(n) return bw_nenne and bw_nenne(n) or n end -- so heißt die Person bei allen
local function NN(l) local r = {}; for _, n in ipairs(l) do table.insert(r, N(n)) end; return table.concat(r, ", ") end
local function sag(n, t) core.chat_send_player(n, t) end
local function alle(t) core.chat_send_all(t) end
local function rund(t, n) -- sauberer, begrenzter Text; ein Umlaut wird nie zerschnitten
	n = n or 120; t = tostring(t or ""):gsub("%c", " "):gsub("^ +", ""):gsub(" +$", ""); if #t <= n then return t end
	while n > 0 and t:byte(n + 1) >= 128 and t:byte(n + 1) < 192 do n = n - 1 end; return t:sub(1, n)
end
local function buch(t, laut) table.insert(d.chronik, {os.time(), t}); while #d.chronik > 300 do table.remove(d.chronik, 1) end; dirty = true; if laut then alle(t) end end
local function neu() d.nr = d.nr + 1; dirty = true; return d.nr end
local function finde(l, id) id = tonumber(id); for i, x in ipairs(l) do if x.id == id then return x, i end end end
local function konto(n) if not d.konto[n] then d.konto[n] = S.start; dirty = true end; return d.konto[n] end
local function ganz(x, von, bis) local z = tonumber(x); if z and z == math.floor(z) and z >= von and z <= bis then return z end end
local function buerger(n) return d.konto[n] ~= nil end
local function amt(n) local l = {}; if d.regierung == n then table.insert(l, "Regierung") end; if d.gericht == n then table.insert(l, "Gericht") end; if hat(d.rat, n) then table.insert(l, "Rat") end; return table.concat(l, ", ") end

-- ---- Geld
local tu = {} -- tu.was(name, felder) -> Fehlertext oder nil
S.tu = tu
local function steuer(b) return math.floor(b * d.regel.steuer / 100) end
local function ueberweise(von, an, b) -- der Rest geht als Steuer in die Kasse
	local st = steuer(b); d.konto[von] = konto(von) - b; d.konto[an] = konto(an) + b - st; d.kasse = d.kasse + st; dirty = true; return st
end
function tu.zahle(n, f)
	local b, an = ganz(f.betrag, 1, 9999), f.an
	if not buerger(an) or an == n then return "Wähle, wer das Geld bekommt." end
	if not b then return "Gib einen ganzen Betrag ab 1 an." end
	if konto(n) < b then return "So viel hast du nicht." end
	local st = ueberweise(n, an, b); buch(("%s zahlt %d Taler an %s%s."):format(N(n), b, N(an), rund(f.zweck) ~= "" and " für: " .. rund(f.zweck, 60) or "")); sag(an, ("%s hat dir %d Taler gezahlt, davon %d Steuer."):format(N(n), b, st))
end

-- ---- Laden der Gemeinde und Markt der Leute
local WAREN = {"default:wood", "default:stonebrick", "default:cobble", "default:brick", "default:glass", "default:tree", "default:sandstonebrick", "default:dirt_with_grass", "stairs:stair_wood", "stairs:stair_brick", "stairs:slab_wood", "default:fence_wood", "default:torch", "doors:door_wood", "default:sign_wall_wood", "wool:white", "wool:red", "wool:blue", "wool:yellow", "wool:green"}
local EINZELN = {["doors:door_wood"] = true, ["default:sign_wall_wood"] = true}
S.WAREN = WAREN
local function menge(w) return EINZELN[w] and 1 or 20 end
local PREIS = 2
function tu.kaufe(n, f)
	if not hat(WAREN, f.ware) then return "Das gibt es hier nicht." end
	if konto(n) < PREIS then return "Dafür fehlt dir Geld." end
	local s, st = core.get_player_by_name(n), ItemStack(f.ware .. " " .. menge(f.ware)); if not s or not s:get_inventory():room_for_item("main", st) then return "Dein Rucksack ist voll." end
	s:get_inventory():add_item("main", st); d.konto[n] = konto(n) - PREIS; d.kasse = d.kasse + PREIS; dirty = true
end
function tu.biete(n, f)
	local p, s = ganz(f.preis, 1, 9999), core.get_player_by_name(n); if not p then return "Gib einen Preis ab 1 Taler an." end; if not s then return end
	local st = s:get_wielded_item(); if st:is_empty() then return "Nimm in die Hand, was du verkaufen willst." end
	local viele = 0; for _, m in ipairs(d.markt) do if m.von == n then viele = viele + 1 end end; if viele >= 5 then return "Du hast schon fünf Angebote." end
	s:set_wielded_item(ItemStack("")); table.insert(d.markt, {id = neu(), von = n, ware = st:to_string(), preis = p})
end
function tu.nimm(n, f)
	local m, i = finde(d.markt, f.id); if not m then return "Das Angebot ist schon weg." end
	local s, st = core.get_player_by_name(n), ItemStack(m.ware); if not s or not s:get_inventory():room_for_item("main", st) then return "Dein Rucksack ist voll." end
	if m.von ~= n then if konto(n) < m.preis then return "Dafür fehlt dir Geld." end; ueberweise(n, m.von, m.preis); buch(("%s kauft bei %s: %s für %d Taler."):format(N(n), N(m.von), S.heisst(st:get_name()), m.preis)); sag(m.von, N(n) .. " hat dein Angebot gekauft.") end
	s:get_inventory():add_item("main", st); table.remove(d.markt, i); dirty = true
end
function S.heisst(name) local x = core.registered_items[name]; return x and (core.strip_colors(core.get_translated_string("de", x.description or name)):gsub("\n.*", "")) or name end

-- ---- Arbeit: Die Regierung vergibt Aufträge und bezahlt sie aus der Kasse
function tu.auftrag(n, f)
	if d.regierung ~= n then return "Aufträge vergibt die Regierung." end
	local l, t = ganz(f.lohn, 1, 500), rund(f.text); if t == "" or not l then return "Beschreibe die Arbeit und nenne den Lohn." end
	if #d.arbeit >= 12 then return "Es gibt schon zwölf offene Aufträge." end
	table.insert(d.arbeit, {id = neu(), text = t, lohn = l, wer = ""}); buch(("Auftrag der Regierung: %s (%d Taler)"):format(t, l), true)
end
function tu.uebernimm(n, f) local a = finde(d.arbeit, f.id); if not a or a.wer ~= "" then return "Den Auftrag hat schon jemand." end; if d.regierung == n then return "Die Regierung gibt sich nicht selbst Aufträge." end; a.wer = n; dirty = true; buch(N(n) .. " übernimmt: " .. a.text) end
function tu.bezahle(n, f)
	local a, i = finde(d.arbeit, f.id); if d.regierung ~= n or not a then return "Das kann nur die Regierung." end
	if a.wer == "" then table.remove(d.arbeit, i); dirty = true; return end
	if d.kasse < a.lohn then return "In der Kasse ist zu wenig Geld." end
	d.kasse = d.kasse - a.lohn; d.konto[a.wer] = konto(a.wer) + a.lohn; table.remove(d.arbeit, i); buch(("%s bekommt %d Taler Lohn für: %s"):format(N(a.wer), a.lohn, a.text), true)
end

-- ---- Land
local function platz_an(p) for i, g in ipairs(W.plaetze) do if math.abs(p.x - g.x) <= g.r and math.abs(p.z - g.z) <= g.r then return i end end end
function tu.land(n, f)
	local i = ganz(f.id, 1, #W.plaetze); if not i or d.land[tostring(i)] then return "Das Grundstück ist schon vergeben." end
	for _, x in pairs(d.land) do if x.von == n then return "Du hast schon ein Grundstück." end end
	if konto(n) < d.regel.land then return "Dafür fehlt dir Geld." end
	d.konto[n] = konto(n) - d.regel.land; d.kasse = d.kasse + d.regel.land; d.land[tostring(i)] = {von = n, mit = {}}; buch(("%s kauft Grundstück %d für %d Taler."):format(N(n), i, d.regel.land), true)
end
function tu.mitbauen(n, f) for _, x in pairs(d.land) do if x.von == n then if not buerger(f.an) or f.an == n then return "Wähle eine Person." end; local k = hat(x.mit, f.an); if k then table.remove(x.mit, k) else table.insert(x.mit, f.an) end; dirty = true; return end end; return "Du hast noch kein Grundstück." end
local geschuetzt = core.is_protected
function core.is_protected(pos, n)
	if S.an and W.modus == "staat" and n ~= LEITUNG then
		local i = platz_an(pos)
		if i then local x = d.land[tostring(i)]; if not x or x.von ~= n and not hat(x.mit, n) then return true end
		elseif d.regel.gemeinde ~= 1 and d.regierung ~= n then
			local darf = false; for _, a in ipairs(d.arbeit) do if a.wer == n then darf = true end end
			if not darf then return true end
		end
	end
	return geschuetzt(pos, n)
end
core.register_on_protection_violation(function(pos, n)
	if S.an and W.modus == "staat" and n ~= "" and n ~= LEITUNG then local i = platz_an(pos); local x = i and d.land[tostring(i)]; sag(n, i and (x and "Dieses Grundstück gehört " .. N(x.von) .. "." or "Dieses Grundstück ist noch zu haben: Rathaus, Seite Land.") or "Das ist Gemeindeland. Hier baut, wer einen Auftrag der Regierung hat.") end
end)

-- ---- Wahlen. art: rat, regierung, gericht oder frage. Erst Kandidatur, dann Wahl.
local DAUER = 240
local function waehler(art) local l = da(); if (art == "regierung" or art == "gericht") and S.form ~= "direkt" then local r = {}; for _, n in ipairs(l) do if hat(d.rat, n) then table.insert(r, n) end end; return r end; return l end
local function setze_amt(art, n)
	if art == "gericht" then d.gericht = n; local k = hat(d.rat, n); if k then table.remove(d.rat, k) end; if d.regierung == n then d.regierung = "" end
	elseif art == "regierung" then d.regierung = n; if d.gericht == n then d.gericht = "" end end
	dirty = true
end
local function mische(l) for i = #l, 2, -1 do local j = math.random(i); l[i], l[j] = l[j], l[i] end; return l end
local function sieger(w) -- nach Stimmen, bei Gleichstand entscheidet das Los
	local l = {}; for n in pairs(w.kand) do table.insert(l, n) end; table.sort(l); mische(l); local platz = {}; for i, n in ipairs(l) do platz[n] = i end
	table.sort(l, function(a, b) local x, y = w.zahl[a] or 0, w.zahl[b] or 0; if x ~= y then return x > y end; return platz[a] < platz[b] end); return l
end
local function rat_neu(l) d.rat = {}; for _, n in ipairs(l) do if d.gericht == n then d.gericht = "" end; table.insert(d.rat, n) end; dirty = true end
function S.wahl(art, sitze, text)
	if d.wahl then return "Es läuft schon eine Wahl." end
	if S.form == "allein" and art ~= "frage" then return "In der Alleinherrschaft gibt es keine Wahlen." end
	if art == "frage" then text = rund(text); if text == "" then return "Schreibe die Frage auf." end; d.wahl = {art = art, text = text, phase = "wahl", kand = {ja = "", nein = ""}, zahl = {}, hat = {}, ende = os.time() + DAUER}; buch("Volksabstimmung: " .. text, true); return end
	if not AMT[art] then return "Diese Wahl gibt es nicht." end
	sitze = ganz(sitze, 1, 15) or math.max(1, math.min(7, 2 * math.floor(#da() / 8) + 1))
	if art == "rat" and S.form == "los" then local l = mische(da()); local r = {}; for i = 1, math.min(sitze, #l) do r[i] = l[i] end; rat_neu(r); buch("Das Los hat entschieden. Im Rat sitzen: " .. NN(r), true); return end
	if #waehler(art) == 0 then return art == "rat" and "Es ist niemand da, der wählen kann." or "Zuerst braucht es einen Rat." end
	d.wahl = {art = art, sitze = art == "rat" and sitze or 1, phase = "kandidatur", kand = {}, zahl = {}, hat = {}, ende = os.time() + DAUER}; buch("Wahl: " .. AMT[art] .. ". Wer kandidiert?", true)
end
function S.weiter()
	local w = d.wahl; if not w then return "Es läuft keine Wahl." end; dirty = true
	if w.phase == "kandidatur" then
		if not next(w.kand) then d.wahl = nil; buch("Niemand kandidiert. Die Wahl fällt aus.", true); return end
		w.phase = "wahl"; w.ende = os.time() + DAUER; alle("Die Wahl hat begonnen. Deine Stimme ist geheim."); return
	end
	local l, erg, zahl = sieger(w), {}, 0; for _, n in ipairs(l) do table.insert(erg, N(n) .. " " .. (w.zahl[n] or 0)); zahl = zahl + (w.zahl[n] or 0) end
	erg = table.concat(erg, ", ")
	if w.art == "frage" then d.wahl = nil; local ja, nein = w.zahl.ja or 0, w.zahl.nein or 0; buch(("Volksabstimmung „%s“: %d ja, %d nein. %s"):format(w.text, ja, nein, ja > nein and "Angenommen." or "Abgelehnt."), true); return end
	if zahl == 0 then d.wahl = nil; buch("Niemand hat gewählt. Die Wahl ist ungültig.", true); return end
	if w.art == "rat" then local r = {}; for _, n in ipairs(l) do if #r < w.sitze and (w.zahl[n] or 0) > 0 then table.insert(r, n) end end; d.wahl = nil; rat_neu(r); buch("Ergebnis: " .. erg .. ". Im Rat sitzen: " .. NN(r) .. ".", true); return end
	if (w.zahl[l[1]] or 0) * 2 <= zahl and #l > 2 and not w.stich then -- keine absolute Mehrheit: Stichwahl
		d.wahl = {art = w.art, sitze = 1, phase = "wahl", kand = {[l[1]] = w.kand[l[1]], [l[2]] = w.kand[l[2]]}, zahl = {}, hat = {}, stich = true, ende = os.time() + DAUER}; buch(("Ergebnis: %s. Niemand hat mehr als die Hälfte. Stichwahl zwischen %s und %s."):format(erg, N(l[1]), N(l[2])), true); return
	end
	d.wahl = nil; setze_amt(w.art, l[1]); buch(("Ergebnis: %s. %s: %s."):format(erg, AMT[w.art], N(l[1])), true)
end
function tu.kandidiere(n, f) local w = d.wahl; if not w or w.phase ~= "kandidatur" then return "Gerade kann man nicht kandidieren." end; if w.kand[n] then w.kand[n] = nil else local t = rund(f.text, 140); if t == "" then return "Schreibe in einem Satz, wofür du stehst." end; w.kand[n] = t end; dirty = true end
function tu.waehle(n, f)
	local w = d.wahl; if not w or w.phase ~= "wahl" then return "Gerade wird nicht gewählt." end
	if not hat(waehler(w.art), n) then return "Bei dieser Wahl stimmt nur der Rat ab." end
	if hat(w.hat, n) then return "Du hast schon gewählt." end; if not w.kand[f.wen] then return "Wähle jemanden aus." end
	table.insert(w.hat, n); w.zahl[f.wen] = (w.zahl[f.wen] or 0) + 1; dirty = true
	local offen = 0; for _, x in ipairs(waehler(w.art)) do if not hat(w.hat, x) then offen = offen + 1 end end; if offen == 0 then S.weiter() end
end

-- ---- Gesetze
local function stimmberechtigt() if S.form == "allein" then return {d.regierung} elseif S.form == "direkt" then return da() end; local l = {}; for _, n in ipairs(da()) do if hat(d.rat, n) then table.insert(l, n) end end; return l end
local function heisst_antrag(a) if a.art == "text" then return a.text elseif a.art == "gemeinde" then return a.wert == 1 and "Alle dürfen auf Gemeindeland bauen." or "Auf Gemeindeland baut nur, wer einen Auftrag hat." end; return REGELN[a.art][1] .. ": " .. a.wert end
S.heisst_antrag = heisst_antrag
local function noetig() return math.max(1, math.min(3, math.ceil(#da() / 4))) end
local function entscheide(a, i, ja)
	table.remove(d.antraege, i); if not ja then buch("Abgelehnt: " .. heisst_antrag(a), true); return end
	if a.art == "text" then table.insert(d.gesetze, {id = a.id, text = a.text}); while #d.gesetze > 20 do table.remove(d.gesetze, 1) end else d.regel[a.art] = a.wert end; buch("Neues Gesetz: " .. heisst_antrag(a), true)
end
local function zaehle(a, i, schluss)
	local l = stimmberechtigt(); local offen = 0; for _, n in ipairs(l) do if not hat(a.hat, n) then offen = offen + 1 end end
	if offen == 0 and #a.hat > 0 or schluss then if #a.hat * 2 < #l or #a.hat == 0 then table.remove(d.antraege, i); buch("Zu wenige haben abgestimmt: " .. heisst_antrag(a), true) else entscheide(a, i, a.ja > a.nein) end; dirty = true end
end
function tu.antrag(n, f)
	local art, t = f.art, rund(f.text, 140); local a = {id = neu(), von = n, art = art, ja = 0, nein = 0, hat = {}, fuer = {n}}
	if #d.antraege >= 8 then return "Es liegen schon acht Anträge vor." end
	if art == "text" then if t == "" then return "Schreibe den Gesetzestext auf." end; a.text = t elseif REGELN[art] then a.wert = ganz(f.wert, REGELN[art][2], REGELN[art][3]); if not a.wert then return ("Erlaubt sind ganze Zahlen von %d bis %d."):format(REGELN[art][2], REGELN[art][3]) end else return "Wähle, worum es geht." end
	table.insert(d.antraege, a); buch(("Antrag von %s: %s"):format(N(n), heisst_antrag(a)), true)
	if S.form == "allein" and d.regierung == n then entscheide(a, #d.antraege, true); return end
	if hat(stimmberechtigt(), n) or d.regierung == n or #a.fuer >= noetig() then a.ende = os.time() + DAUER end
end
function tu.unterstuetze(n, f) local a = finde(d.antraege, f.id); if not a or a.ende then return end; if hat(a.fuer, n) then return "Du unterstützt den Antrag schon." end; table.insert(a.fuer, n); if #a.fuer >= noetig() then a.ende = os.time() + DAUER; alle("Genug Unterschriften. Abgestimmt wird über: " .. heisst_antrag(a)) end; dirty = true end
function tu.stimme(n, f)
	local a, i = finde(d.antraege, f.id); if not a or not a.ende and S.form ~= "allein" then return "Darüber wird gerade nicht abgestimmt." end
	if not hat(stimmberechtigt(), n) then return S.form == "allein" and "Das entscheidet nur, wer herrscht." or "Hier stimmt nur der Rat ab." end; if hat(a.hat, n) then return "Du hast schon abgestimmt." end
	table.insert(a.hat, n); if f.ja then a.ja = a.ja + 1 else a.nein = a.nein + 1 end; buch(("%s stimmt mit %s: %s"):format(N(n), f.ja and "Ja" or "Nein", heisst_antrag(a))); zaehle(a, i)
end

-- ---- Gericht: erst Klage, dann Antwort, dann Urteil. Ausschließen kann es niemanden, das darf nur die Lehrkraft.
function tu.klage(n, f) local t = rund(f.text, 160); if t == "" then return "Beschreibe, was passiert ist." end; if #d.klagen >= 10 then return "Das Gericht hat schon zehn Klagen." end
	local k = {id = neu(), von = n, text = t, antwort = "", ab = os.time() + 90}
	if f.gegen == "gesetz" then local g = finde(d.gesetze, f.gesetz); if not g then return "Wähle ein Gesetz." end; k.gesetz = g.id; k.gegen = "Gesetz „" .. g.text .. "“"; k.ab = 0 elseif buerger(f.gegen) and f.gegen ~= n then k.gegen = f.gegen; sag(f.gegen, N(n) .. " klagt gegen dich. Im Rathaus unter „Gericht“ kannst du antworten.") else return "Wähle, gegen wen du klagst." end
	table.insert(d.klagen, k); buch(("%s klagt gegen %s: %s"):format(N(n), N(k.gegen), t), true) end
function tu.antworte(n, f) local k = finde(d.klagen, f.id); if not k or k.gegen ~= n then return "Diese Klage betrifft dich nicht." end; k.antwort = rund(f.text, 160); dirty = true end
function tu.urteile(n, f)
	local k, i = finde(d.klagen, f.id); if d.gericht ~= n then return "Urteile spricht nur das Gericht." end; if not k then return end; if k.von == n or k.gegen == n then return "In eigener Sache darfst du nicht urteilen. Die Lehrkraft hilft weiter." end
	local grund = rund(f.text, 160); if grund == "" then return "Ein Urteil braucht eine Begründung." end
	if f.ja and k.antwort == "" and os.time() < k.ab then return "Zuerst muss " .. N(k.gegen) .. " antworten können. Warte noch etwas." end
	table.remove(d.klagen, i)
	if not f.ja then buch(("Urteil: Die Klage von %s gegen %s ist abgewiesen. %s"):format(N(k.von), N(k.gegen), grund), true); return end
	if k.gesetz then local _, j = finde(d.gesetze, k.gesetz); if j then table.remove(d.gesetze, j) end; buch(("Urteil: Das %s ist aufgehoben. %s"):format(k.gegen, grund), true); return end
	local b = math.min(ganz(f.betrag, 0, 50) or 0, konto(k.gegen)); d.konto[k.gegen] = konto(k.gegen) - b; d.konto[k.von] = konto(k.von) + b; buch(("Urteil: %s zahlt %d Taler an %s. %s"):format(N(k.gegen), b, N(k.von), grund), true)
end

-- ---- Die Zeit: Monatsende und Fristen
local function monat()
	d.monat = d.monat + 1; local l, arm = da(), false
	for _, n in ipairs(l) do local b = d.regel.grund + (amt(n) ~= "" and d.regel.gehalt or 0); if d.kasse >= b then d.kasse = d.kasse - b; d.konto[n] = konto(n) + b else arm = true end end
	buch(("Monat %d: Grundbetrag %d, Gehalt %d Taler. In der Kasse sind %d Taler.%s"):format(d.monat, d.regel.grund, d.regel.gehalt, d.kasse, arm and " Das Geld hat nicht für alle gereicht!" or ""), true)
end
local seit = 0
function S.tick(dt)
	if not S.an then return end; local j = os.time()
	for _, n in ipairs(da()) do konto(n) end
	if d.wahl and j >= d.wahl.ende then S.weiter() end
	for i = #d.antraege, 1, -1 do local a = d.antraege[i]; if a.ende and j >= a.ende and S.form ~= "allein" then zaehle(a, i, true) end end
	if #da() > 0 and not S.halt then seit = seit + dt; if seit >= S.monat * 60 then seit = 0; monat() end end
end

-- ---- Die Lehrkraft
function S.richte(x) -- aus der Ordnung
	x = x or {}; local war = S.an; S.an = x.an == true; S.form = S.FORMEN[x.form] and x.form or "demokratie"; S.start = ganz(x.start, 0, 500) or 50; S.monat = ganz(x.monat, 1, 60) or 5
	if S.an and not war then for _, n in ipairs(da()) do konto(n) end end
	if S.an ~= war and S.umgestellt then S.umgestellt() end
end
-- Die Lehrkraft schüttet Geld aus oder zieht es ein: bei einer Person, bei allen mit Konto oder bei der Kasse. Prozent meint immer den eigenen Kontostand.
local function geld(x)
	local proz, nimm = x.art == "prozent", x.nimm == true; local b = ganz(x.betrag, 1, proz and 100 or 9999); if not b then return proz and "Gib ganze Prozent von 1 bis 100 an." or "Gib einen ganzen Betrag von 1 bis 9999 an." end
	local function teil(hat) local t = proz and math.floor(hat * b / 100 + .5) or b; return nimm and math.min(t, hat) or t end
	local was = b .. (proz and " Prozent" or " Taler")
	if x.n == "kasse" then local t = teil(d.kasse); if t == 0 then return "Dabei ändert sich nichts." end; d.kasse = d.kasse + (nimm and -t or t); buch(("Die Lehrkraft %s: %s, das sind %d Taler."):format(nimm and "nimmt Geld aus der Kasse" or "füllt die Kasse auf", was, t), true); return end
	local l = {}; if x.n == "alle" then for n in pairs(d.konto) do table.insert(l, n) end; table.sort(l) elseif type(x.n) == "string" and buerger(x.n) then l = {x.n} else return "Diese Person hat kein Konto." end
	local plan, summe = {}, 0; for _, n in ipairs(l) do plan[n] = teil(konto(n)); summe = summe + plan[n] end
	if summe == 0 then return "Dabei ändert sich nichts." end
	if x.kasse and not nimm and d.kasse < summe then return ("In der Kasse sind nur %d Taler, gebraucht werden %d."):format(d.kasse, summe) end
	for _, n in ipairs(l) do local t = plan[n]; d.konto[n] = konto(n) + (nimm and -t or t); if t > 0 then sag(n, (nimm and "Die Lehrkraft zieht %d Taler bei dir ein. Du hast jetzt %d." or "Die Lehrkraft gibt dir %d Taler. Du hast jetzt %d."):format(t, d.konto[n])) end end
	if x.kasse then d.kasse = d.kasse + (nimm and summe or -summe) end; dirty = true
	buch(("Die Lehrkraft %s %s %s%s, zusammen %d Taler."):format(nimm and "zieht bei" or "gibt", x.n == "alle" and "allen" or N(x.n), was, (nimm and " ein" or "") .. (x.kasse and (nimm and " für die Kasse" or " aus der Kasse") or ""), summe), x.n == "alle")
end
function S.leite(x)
	if x.was == "neu" then d = frisch(); dirty = true; for _, n in ipairs(da()) do konto(n) end; buch("Der Staat ist neu gegründet.", true); return end
	if x.was == "wahl" then return S.wahl(x.art, x.sitze, x.text) elseif x.was == "weiter" then return S.weiter() elseif x.was == "abbruch" then d.wahl = nil; buch("Die Lehrkraft hat die Wahl abgebrochen.", true); return end
	if x.was == "amt" then if not AMT[x.art] then return "Dieses Amt gibt es nicht." end; if x.n ~= "" and not buerger(x.n) then return "Diese Person war noch nicht in der Welt." end; if x.art == "rat" then local k = hat(d.rat, x.n); if k then table.remove(d.rat, k) else if d.gericht == x.n then d.gericht = "" end; table.insert(d.rat, x.n) end; dirty = true elseif x.n == "" then d[x.art] = ""; dirty = true else setze_amt(x.art, x.n) end; buch(("Die Lehrkraft ändert ein Amt: %s, %s."):format(AMT[x.art], x.n == "" and "niemand" or N(x.n)), true); return end
	if x.was == "geld" then return geld(x) end
	return "Das gibt es nicht."
end
function S.stand() local k = {}; for n, b in pairs(d.konto) do table.insert(k, {n = n, b = b, amt = amt(n)}) end; table.sort(k, function(a, b) return a.n < b.n end); local w = d.wahl; local c = {}; for i = math.max(1, #d.chronik - 99), #d.chronik do table.insert(c, d.chronik[i]) end
	return {an = S.an, form = S.form, kasse = d.kasse, monat = d.monat, konten = k, regel = d.regel, wahl = w and {art = w.art, phase = w.phase, text = w.text, hat = #w.hat, von = #waehler(w.art), rest = math.max(0, w.ende - os.time())} or nil, chronik = c, gesetze = #d.gesetze} end
S.sicht = {N = N, NN = NN, d = function() return d end, amt = amt, konto = konto, da = da, waehler = waehler, stimmberechtigt = stimmberechtigt, noetig = noetig, REGELN = REGELN, REIHE = REIHE, AMT = AMT, menge = menge, PREIS = PREIS, hat = hat, buerger = buerger}
S.sichere = sichere
