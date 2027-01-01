-- Das Rathaus: die Anzeige zum Staat (staat.lua). Hier wird nichts entschieden, nur gezeigt und weitergereicht.
local S, V = bw_staat, bw_staat.sicht
local e = core.formspec_escape
local N, NN = V.N, V.NN
local offen, wahl = {}, {} -- Name -> Seite; Name -> gemerkte Auswahl
local SEITEN = {{"start", "Überblick"}, {"geld", "Geld"}, {"laden", "Laden"}, {"markt", "Markt"}, {"arbeit", "Arbeit"}, {"land", "Land"}, {"wahl", "Wahlen"}, {"gesetze", "Gesetze"}, {"gericht", "Gericht"}, {"chronik", "Chronik"}}

local function text(x, y, t, groesse, farbe) return ("style_type[label;font_size=%s;textcolor=%s]label[%s,%s;%s]"):format(groesse or "", farbe or "#FFFFFF", x, y, e(t)) end
local function absatz(x, y, b, h, t) return ("style_type[textarea;textcolor=#FFFFFF]textarea[%s,%s;%s,%s;;;%s]"):format(x, y, b, h, e(t)) end
local function knopf(x, y, b, name, t) return ("button[%s,%s;%s,0.8;%s;%s]"):format(x, y, b, name, e(t)) end
local function feld(x, y, b, name, titel, wert) return ("field_close_on_enter[%s;false]field[%s,%s;%s,0.8;%s;%s;%s]"):format(name, x, y, b, name, e(titel), e(wert or "")) end
local function liste(x, y, b, name, l, i) local r = {}; for _, t in ipairs(l) do table.insert(r, e(t)) end; return ("dropdown[%s,%s;%s,0.8;%s;%s;%d;true]"):format(x, y, b, name, table.concat(r, ","), i or 1) end
local function kasten(x, y, b, h) return ("box[%s,%s;%s,%s;#FFFFFF1C]"):format(x, y, b, h) end
local function andere(n) local l = {}; for k in pairs(V.d().konto) do if k ~= n then table.insert(l, k) end end; table.sort(l); return l end
local function heissen(l) local r = {}; for _, n in ipairs(l) do table.insert(r, N(n)) end; return r end
local function rest(bis) local r = math.max(0, bis - os.time()); return ("%d:%02d"):format(math.floor(r / 60), r % 60) end
local function kurz(t, n) t = t or ""; if #t <= n then return t end; t = t:sub(1, n); while #t > 0 and t:byte(-1) >= 128 do t = t:sub(1, -2) end; return t .. "…" end

local Z = {}
function Z.start(n, d)
	local a, t = V.amt(n), {}
	for _, k in ipairs(V.REIHE) do if k ~= "gemeinde" then table.insert(t, V.REGELN[k][1] .. ": " .. d.regel[k]) end end
	local rat = #d.rat > 0 and NN(d.rat) or "noch niemand"
	return kasten(3.4, 1, 6, 2.2) .. text(3.7, 1.5, bw_leitet(n) and "Du beaufsichtigst den Staat." or "Du hast " .. V.konto(n) .. " Taler.", "+6", "#FFC83D") .. text(3.7, 2.3, bw_leitet(n) and "" or a ~= "" and "Dein Amt: " .. a or "Du bist Bürgerin oder Bürger.") ..
		kasten(9.6, 1, 6, 2.2) .. text(9.9, 1.5, "In der Kasse: " .. d.kasse .. " Taler", "+6", "#FFC83D") .. text(9.9, 2.3, "Monat " .. d.monat .. ", ein Monat dauert " .. S.monat .. " Minuten") ..
		absatz(3.4, 3.4, 12.2, 1, S.FORMEN[S.form]) .. absatz(3.4, 4.3, 6, 3.6, "Regierung: " .. (d.regierung ~= "" and N(d.regierung) or "noch niemand") .. "\nGericht: " .. (d.gericht ~= "" and N(d.gericht) or "noch niemand") .. "\nRat: " .. rat) .. absatz(9.6, 4.3, 6, 3.6, table.concat(t, "\n")) .. text(3.4, 8.2, "Grundrechte: Darüber wird nicht abgestimmt.", "+2", "#FFC83D") .. absatz(3.4, 8.5, 12.2, 2.4, table.concat(S.GRUNDRECHTE, "\n"))
end
function Z.geld(n, d)
	local l = andere(n); if #l == 0 then return text(3.4, 1.5, "Es ist noch niemand da, dem du etwas zahlen kannst.") end
	return text(3.4, 1.5, "Du hast " .. V.konto(n) .. " Taler.", "+6", "#FFC83D") .. text(3.4, 2.4, "An wen?") .. liste(3.4, 2.6, 5, "an", heissen(l)) .. feld(8.8, 2.6, 2.4, "betrag", "Taler") .. feld(3.4, 4.2, 7.8, "zweck", "Wofür?") .. knopf(11.6, 4.2, 4, "tu_zahle", "Bezahlen") .. absatz(3.4, 5.4, 12.2, 2, "Von jeder Zahlung gehen " .. d.regel.steuer .. " Prozent als Steuer in die Kasse. Die Kasse bezahlt Grundbetrag, Gehälter und Aufträge.")
end
function Z.laden()
	local o = {text(3.4, 1.3, "Jedes Paket kostet " .. V.PREIS .. " Taler. Das Geld geht in die Kasse.")}
	for i, w in ipairs(S.WAREN) do local x, y = 3.4 + (i - 1) % 7 * 1.75, 1.8 + math.floor((i - 1) / 7) * 1.95; table.insert(o, ("item_image_button[%s,%s;1.5,1.5;%s;kauf_%d;]tooltip[kauf_%d;%s]"):format(x, y, w, i, i, e(V.menge(w) .. " × " .. S.heisst(w)))) end
	return table.concat(o) .. text(3.4, 8.2, "Zeig auf ein Bild oder tippe es an, dann steht dort, was es ist.")
end
function Z.markt(n, d)
	local o = {text(3.4, 1.3, "Verkaufe, was du gerade in der Hand hältst:"), feld(3.4, 2, 3, "preis", "Preis in Taler"), knopf(6.6, 2, 4, "tu_biete", "Anbieten")}
	for i, m in ipairs(d.markt) do if i <= 10 then local st, x, y = ItemStack(m.ware), 3.4 + (i - 1) % 2 * 6.2, 3.3 + math.floor((i - 1) / 2) * 1.4; table.insert(o, kasten(x, y, 6, 1.2) .. ("item_image[%s,%s;1,1;%s]"):format(x + .1, y + .1, st:get_name()) .. text(x + 1.3, y + .4, st:get_count() .. " × " .. kurz(S.heisst(st:get_name()), 18)) .. text(x + 1.3, y + .85, "von " .. kurz(N(m.von), 20)) .. knopf(x + 4, y + .2, 1.8, "id_nimm_" .. m.id, m.von == n and "Zurück" or m.preis .. " Taler")) end end
	if #d.markt == 0 then table.insert(o, text(3.4, 3.8, "Es gibt noch keine Angebote.")) end; return table.concat(o)
end
function Z.arbeit(n, d)
	local o, reg = {}, d.regierung == n; if reg then table.insert(o, feld(3.4, 1.5, 7, "text", "Was soll getan werden?") .. feld(10.6, 1.5, 1.8, "lohn", "Lohn") .. knopf(12.6, 1.5, 3, "tu_auftrag", "Vergeben")) else table.insert(o, text(3.4, 1.3, "Die Regierung vergibt Aufträge. Wer einen hat, darf auf Gemeindeland bauen.")) end
	for i, a in ipairs(d.arbeit) do if i <= 7 then local y = 2.7 + (i - 1) * 1.1; table.insert(o, kasten(3.4, y, 12.2, 1) .. text(3.6, y + .3, kurz(a.text, 70)) .. text(3.6, y + .75, a.lohn .. " Taler" .. (a.wer ~= "" and ", übernommen von " .. N(a.wer) or "")) .. (reg and knopf(12.4, y + .1, 3, "id_bezahle_" .. a.id, a.wer == "" and "Streichen" or "Bezahlen") or a.wer == "" and not bw_leitet(n) and knopf(12.4, y + .1, 3, "id_uebernimm_" .. a.id, "Übernehmen") or "")) end end
	if #d.arbeit == 0 then table.insert(o, text(3.4, 3, "Gerade gibt es keine Aufträge.")) end; return table.concat(o)
end
function Z.land(n, d)
	if #bw_welten.plaetze == 0 or bw_welten.modus ~= "staat" then return text(3.4, 1.5, "Grundstücke zum Kaufen gibt es in der Welt „Unser Staat“.") end
	local o, eigen = {text(3.4, 1.3, "Ein Grundstück kostet " .. d.regel.land .. " Taler. Jede Person kann eines kaufen.")}, nil
	-- Angeordnet wie in der Welt: oben liegt das Rathaus, unten der Eingang.
	for i in ipairs(bw_welten.plaetze) do local x, y, b = 3.4 + (i - 1) % 6 * 2.05, 6.9 - math.floor((i - 1) / 6) * 1.3, d.land[tostring(i)]; if b and b.von == n then eigen = b end; table.insert(o, kasten(x, y, 1.95, 1.2) .. text(x + .1, y + .25, "Nr. " .. i, "-2") .. (b and text(x + .1, y + .75, kurz(N(b.von), 13), "-1") or not bw_leitet(n) and knopf(x + .1, y + .42, 1.75, "id_land_" .. i, "Kaufen") or text(x + .1, y + .75, "frei", "-1"))) end
	if eigen and #andere(n) > 0 then table.insert(o, text(3.4, 8.3, "Auf deinem Grundstück dürfen mitbauen: " .. (#eigen.mit > 0 and NN(eigen.mit) or "niemand")) .. liste(3.4, 8.7, 5, "an", heissen(andere(n))) .. knopf(8.7, 8.7, 5, "tu_mitbauen", "Erlauben oder entziehen")) end
	return table.concat(o)
end
function Z.wahl(n, d)
	local w = d.wahl; if not w then return absatz(3.4, 1.2, 12.2, 3, "Gerade läuft keine Wahl.\n\nWahlen beginnt die Lehrkraft. Den Rat wählt ihr alle, der Rat wählt dann Regierung und Gericht.") end
	local o = {text(3.4, 1.5, w.art == "frage" and "Volksabstimmung" or "Wahl: " .. V.AMT[w.art], "+6", "#FFC83D"), text(12, 1.5, "noch " .. rest(w.ende))}; if w.text then table.insert(o, absatz(3.4, 1.9, 12.2, 1, w.text)) end
	local l = {}; for k in pairs(w.kand) do table.insert(l, k) end; table.sort(l); local kann = w.phase == "wahl" and V.hat(V.waehler(w.art), n) and not V.hat(w.hat, n)
	for i, k in ipairs(l) do if i <= 12 then local y = 2.8 + math.floor((i - 1) / 2) * 1.15; local x = 3.4 + (i - 1) % 2 * 6.2; table.insert(o, kasten(x, y, 6, 1.05) .. text(x + .2, y + .3, w.art == "frage" and (k == "ja" and "Ja" or "Nein") or kurz(N(k), 20), "+2") .. text(x + .2, y + .8, kurz(w.kand[k], 38), "-2") .. ("tooltip[%s,%s;4,1;%s]"):format(x, y, e(w.kand[k])) .. (kann and knopf(x + 4.3, y + .12, 1.6, "wen_" .. k, "Wählen") or "")) end end
	if w.phase == "kandidatur" then table.insert(o, #l == 0 and text(3.4, 3.2, "Noch kandidiert niemand.") or ""); if not bw_leitet(n) then table.insert(o, w.kand[n] and knopf(3.4, 9.9, 5, "tu_kandidiere", "Kandidatur zurückziehen") or feld(3.4, 9.9, 8.6, "text", "Wofür stehst du? Ein Satz.") .. knopf(12.2, 9.9, 3.4, "tu_kandidiere", "Kandidieren")) end
	else table.insert(o, text(3.4, 10.2, #w.hat .. " von " .. #V.waehler(w.art) .. " haben gewählt." .. (V.hat(w.hat, n) and " Deine Stimme ist gezählt." or kann and " Niemand sieht, wen du wählst." or not bw_leitet(n) and " Hier wählt nur der Rat." or ""))) end
	return table.concat(o)
end
function Z.gesetze(n, d)
	local o, st = {}, V.hat(V.stimmberechtigt(), n)
	for i, a in ipairs(d.antraege) do if i <= 4 then local y = 1 + (i - 1) * 1.1; table.insert(o, kasten(3.4, y, 12.2, 1) .. text(3.6, y + .3, kurz(S.heisst_antrag(a), 62)) .. text(3.6, y + .75, "von " .. N(a.von) .. (a.ende and (", %d ja, %d nein, noch %s"):format(a.ja, a.nein, rest(a.ende)) or S.form == "allein" and "" or (", %d von %d Unterschriften"):format(#a.fuer, V.noetig())), "-1") .. ("tooltip[3.4,%s;7,1;%s]"):format(y, e(S.heisst_antrag(a))) .. ((a.ende or S.form == "allein") and st and not V.hat(a.hat, n) and knopf(12, y + .1, 1.6, "id_ja_" .. a.id, "Ja") .. knopf(13.8, y + .1, 1.6, "id_nein_" .. a.id, "Nein") or not a.ende and S.form ~= "allein" and not bw_leitet(n) and not V.hat(a.fuer, n) and knopf(12, y + .1, 3.4, "id_unterstuetze_" .. a.id, "Unterschreiben") or "")) end end
	if #d.antraege == 0 then table.insert(o, text(3.4, 1.4, "Es liegt kein Antrag vor.")) end
	if not bw_leitet(n) then local l = {"Eigener Gesetzestext"}; for _, k in ipairs(V.REIHE) do table.insert(l, V.REGELN[k][1]) end; table.insert(o, text(3.4, 5.75, "Neuer Antrag", "+2", "#FFC83D") .. liste(3.4, 6, 6.8, "art", l, 1) .. feld(10.4, 6, 1.6, "wert", "Zahl") .. feld(3.4, 7.3, 8.6, "text", "oder Gesetzestext") .. knopf(12.2, 7.3, 3.4, "tu_antrag", "Einreichen")) end
	local g = {}; for _, x in ipairs(d.gesetze) do table.insert(g, "§ " .. x.id .. "  " .. x.text) end; table.insert(o, text(3.4, 8.6, "Eure Gesetze", "+2", "#FFC83D") .. absatz(3.4, 8.8, 12.2, 2.1, #g > 0 and table.concat(g, "\n") or "Noch keine.")); return table.concat(o)
end
function Z.gericht(n, d)
	local o, k = {}, nil; for i, x in ipairs(d.klagen) do if x.id == wahl[n] then k = x end end; k = k or d.klagen[1]
	if k then
		if #d.klagen > 1 then for i, x in ipairs(d.klagen) do if i <= 8 then table.insert(o, knopf(3.4 + (i - 1) * 1.5, .9, 1.4, "zeig_" .. x.id, "Fall " .. i)) end end end
		table.insert(o, absatz(3.4, 1.9, 12.2, 2.5, N(k.von) .. " klagt gegen " .. N(k.gegen) .. ":\n" .. k.text .. "\n\nAntwort: " .. (k.antwort ~= "" and k.antwort or k.gesetz and "Beim Gesetz ist keine nötig." or "steht noch aus")))
		if d.gericht == n then table.insert(o, feld(3.4, 5, 9.4, "urteil", "Urteil mit Begründung") .. feld(13, 5, 2.6, "betrag", "Zahlung") .. knopf(3.4, 6, 6, "id_recht_" .. k.id, "Klage hat recht") .. knopf(9.6, 6, 6, "id_abweis_" .. k.id, "Klage abweisen")) elseif k.gegen == n then table.insert(o, feld(3.4, 5, 8.6, "antwort", "Deine Sicht") .. knopf(12.2, 5, 3.4, "id_antworte_" .. k.id, "Antworten")) end
	else table.insert(o, text(3.4, 1.4, "Es gibt keine Klagen.")) end
	if not bw_leitet(n) then local l = {"ein Gesetz (Nummer angeben)"}; for _, x in ipairs(andere(n)) do table.insert(l, N(x)) end; table.insert(o, text(3.4, 7.5, "Klage einreichen", "+2", "#FFC83D") .. liste(3.4, 7.8, 6, "gegen", l, 1) .. feld(9.6, 7.8, 2.4, "gesetz", "§") .. feld(3.4, 9.1, 8.6, "text", "Was ist passiert?") .. knopf(12.2, 9.1, 3.4, "tu_klage", "Klagen")) end
	return table.concat(o) .. absatz(3.4, 10.05, 12.2, 1, "Das Gericht kann eine Zahlung festlegen oder ein Gesetz aufheben.\nAusschließen darf es niemanden.")
end
function Z.chronik(_, d) local l = {}; for i = #d.chronik, math.max(1, #d.chronik - 60), -1 do table.insert(l, os.date("%H:%M", d.chronik[i][1]) .. "  " .. d.chronik[i][2]) end; return absatz(3.4, 1, 12.2, 9.8, #l > 0 and table.concat(l, "\n") or "Noch ist nichts passiert.") end

local function zeige(n, seite, melde)
	if not S.an then core.close_formspec(n, "blattwerk:rathaus"); return end
	seite = Z[seite] and seite or "start"; offen[n] = seite
	local o = {"formspec_version[6]size[16,11.9]", text(.4, .45, "Rathaus", "+8", "#FFC83D")}
	for i, s in ipairs(SEITEN) do table.insert(o, (s[1] == seite and ("style[seite_%s;bgimg=blattwerk_knopf_gelb.png;textcolor=#17324D]"):format(s[1]) or "") .. knopf(.3, .9 + (i - 1) * .95, 2.8, "seite_" .. s[1], s[2])) end
	table.insert(o, Z[seite](n, V.d())); table.insert(o, "button_exit[13.2,.1;2.5,.7;zu;Zurück]"); table.insert(o, "button[10.5,.1;2.5,.7;neu;Neu laden]")
	if melde then table.insert(o, "box[3.4,11;12.2,.7;#FFC83DFF]" .. text(3.6, 11.35, melde, "", "#17324D")) end
	core.show_formspec(n, "blattwerk:rathaus", table.concat(o))
end
S.zeige = zeige

core.register_on_player_receive_fields(function(sp, form, f)
	if form ~= "blattwerk:rathaus" then return end
	local n = sp:get_player_name(); local seite = offen[n] or "start"
	if f.quit or f.zu then offen[n] = nil; return true end; if not S.an then return true end
	for k in pairs(f) do local s = k:match("^seite_(%a+)$"); if s then wahl[n] = nil; zeige(n, s); return true end end
	if f.neu then zeige(n, seite); return true end
	for k in pairs(f) do local z = k:match("^zeig_(%d+)$"); if z then wahl[n] = tonumber(z); zeige(n, seite); return true end end
	if bw_leitet(n) then return true end -- schaut nur zu; geleitet wird über „Verwalten“
	local d, was, x = V.d(), nil, {}
	for k, v in pairs(f) do x[k] = v end
	x.an = andere(n)[tonumber(f.an) or 0]
	for k in pairs(f) do
		local t = k:match("^tu_(%a+)$"); local a, id = k:match("^id_(%a+)_(%d+)$"); local wen, ware = k:match("^wen_(.+)$"), k:match("^kauf_(%d+)$")
		if t then was = t elseif a then was = a; x.id = id elseif wen then was = "waehle"; x.wen = wen elseif ware then was = "kaufe"; x.ware = S.WAREN[tonumber(ware)] end
	end
	if not was then return true end
	if was == "ja" or was == "nein" then x.ja = was == "ja"; was = "stimme" elseif was == "recht" or was == "abweis" then x.ja = was == "recht"; x.text = f.urteil; was = "urteile" elseif was == "antworte" then x.text = f.antwort
	elseif was == "antrag" then local i = tonumber(f.art) or 1; x.art = i == 1 and "text" or V.REIHE[i - 1] elseif was == "klage" then local i = tonumber(f.gegen) or 1; x.gegen = i == 1 and "gesetz" or andere(n)[i - 1] end
	if not S.tu[was] then return true end
	local fehler = S.tu[was](n, x); zeige(n, seite, fehler or was == "kaufe" and "Gekauft. Du hast noch " .. V.konto(n) .. " Taler." or "Erledigt."); return true
end)
core.register_on_leaveplayer(function(sp) offen[sp:get_player_name()] = nil end)

-- Eigene Seite im Rucksack (Taste I), solange der Staat an ist
sfinv.register_page("blattwerk:staat", {title = "Staat", is_in_nav = function() return S.an end,
	get = function(self, sp, kontext) local n = sp:get_player_name(); return sfinv.make_formspec(sp, kontext, "label[0.4,0.6;" .. e(bw_leitet(n) and "Du beaufsichtigst den Staat." or "Du hast " .. V.konto(n) .. " Taler." .. (V.amt(n) ~= "" and " Dein Amt: " .. V.amt(n) or "")) .. "]button[0.4,1.4;4,1;rathaus;Ins Rathaus]label[0.4,2.6;" .. e("Dort findest du Geld, Laden, Wahlen,\nGesetze und Gericht.") .. "]", true) end,
	on_player_receive_fields = function(self, sp, kontext, f) if f.rathaus then zeige(sp:get_player_name(), "start"); return true end end})
function S.umgestellt() for _, sp in ipairs(core.get_connected_players()) do local n = sp:get_player_name(); if offen[n] then core.close_formspec(n, "blattwerk:rathaus") end; local k = sfinv.get_or_create_context(sp); k.page = nil; sfinv.set_player_inventory_formspec(sp, k) end end

-- Ein Schalter für die Welt: rechtsklicken öffnet das Rathaus
core.register_node("blattwerk:rathaus", {description = "Rathaus-Schalter", tiles = {"default_gold_block.png", "default_gold_block.png", "blattwerk_blatt_seite.png", "blattwerk_blatt_seite.png", "blattwerk_blatt_seite.png", "blattwerk_blatt.png"}, paramtype2 = "facedir", light_source = 8, groups = {cracky = 2, not_in_creative_inventory = 1}, on_rightclick = function(_, _, sp) if S.an then zeige(sp:get_player_name(), "start") else core.chat_send_player(sp:get_player_name(), "Der Staat ist gerade ausgeschaltet.") end end})

-- Im Staat gibt es nichts umsonst: Wer mitspielt, kauft im Laden oder handelt.
local frei = core.is_creative_enabled
function core.is_creative_enabled(n) if S.an and n and n ~= "" and not bw_leitet(n) then return false end; return frei(n) end

local tafel = {}
core.register_on_joinplayer(function(sp) tafel[sp:get_player_name()] = {t = "", id = sp:hud_add({type = "text", position = {x = 1, y = 0}, offset = {x = -18, y = 22}, alignment = {x = -1, y = 1}, number = 0xFFC83D, text = "", size = {x = 1.5, y = 1.5}, style = 1, z_index = 810})} end)
core.register_on_leaveplayer(function(sp) tafel[sp:get_player_name()] = nil end)
local zeit = 0
core.register_globalstep(function(dt)
	zeit = zeit + dt; if zeit < 1 then return end; S.tick(zeit); zeit = 0
	for _, sp in ipairs(core.get_connected_players()) do local n = sp:get_player_name(); local h, w, t = tafel[n], V.d().wahl, ""; if S.an and not bw_leitet(n) then t = V.konto(n) .. " Taler" .. (V.amt(n) ~= "" and "\n" .. V.amt(n) or "") .. (w and "\nWahl im Rathaus (Rucksack)" or "") end; if h and h.t ~= t then h.t = t; sp:hud_change(h.id, "text", t) end end
end)
local function immer() S.sichere(); core.after(5, immer) end
core.after(5, immer); core.register_on_shutdown(S.sichere)
