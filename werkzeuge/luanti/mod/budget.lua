-- „Dorf mit Zukunft“: Jedes Team hat dasselbe Budget und bucht jede Maßnahme, bevor es baut. Die Preise stehen auch auf dem Blatt LU16a.
-- Gebaut wird weiter frei. Der Zähler rechnet nur und zeigt allen, wofür ein Team sein Geld ausgegeben hat.
if bw_welten.modus ~= "dorfzukunft" then return end
local e = core.formspec_escape
local lager = core.get_mod_storage()
local TEAMS = {"Rot", "Blau", "Gelb", "Grün", "Orange", "Lila", "Türkis", "Rosa"}
local DINGE = {{"Haus umbauen", 150}, {"Neubau", 300}, {"Windrad", 400}, {"Solardach", 100}, {"Bushaltestelle", 100}, {"Laden", 200}, {"Baumreihe", 50}}
local D = core.parse_json(lager:get_string("budget") ~= "" and lager:get_string("budget") or "null") or {geld = 1000, team = {}, liste = {}}
D.team, D.liste = D.team or {}, D.liste or {}
local M = {}; bw_budget = M
function M.daten() return D end
local function sichere() lager:set_string("budget", core.write_json(D)) end
local function eintraege(t) local l = {}; for i, b in ipairs(D.liste) do if b.t == t then table.insert(l, {i = i, was = DINGE[b.d][1], preis = DINGE[b.d][2], x = b.x, z = b.z, von = b.von}) end end; return l end
function M.rest(t) local r = D.geld; for _, b in ipairs(eintraege(t)) do r = r - b.preis end; return r end
function M.waehle(n, t) if TEAMS[t] and not bw_leitet(n) then D.team[n] = t; sichere() end end
function M.buche(n, d, x, z)
	local t, w = D.team[n], DINGE[d]; if not w then return "Das gibt es nicht." elseif not t then return "Wähle zuerst dein Team." end
	if M.rest(t) < w[2] then return ("Dafür reicht es nicht: %s kostet %d, ihr habt noch %d Taler."):format(w[1], w[2], M.rest(t)) end
	if #D.liste >= 400 then return "Die Liste ist voll." end
	table.insert(D.liste, {t = t, d = d, x = x, z = z, von = n}); sichere(); return nil, ("Gebucht: %s. Ihr habt noch %d Taler."):format(w[1], M.rest(t))
end
function M.streiche(n, i) local b = D.liste[i]; if not b or (not bw_leitet(n) and b.t ~= D.team[n]) then return "Das könnt nur ihr selbst streichen, wenn es eure Maßnahme ist." end; table.remove(D.liste, i); sichere(); return nil, "Gestrichen, das Geld ist wieder da." end
function M.stelle(n, g) g = tonumber(g); if not bw_leitet(n) then return "Das darf nur die Lehrkraft." elseif not g or g ~= g or g < 100 or g > 100000 then return "Gib einen Betrag zwischen 100 und 100000 ein." end; D.geld = math.floor(g); sichere(); return nil, "Alle Teams haben jetzt " .. D.geld .. " Taler." end
function bw_welten.zeile_fuer(n) local t = D.team[n]; if bw_leitet(n) then return nil end; return t and ("Team %s: noch %d von %d Talern"):format(TEAMS[t], M.rest(t), D.geld) or "Budget: im Rucksack dein Team wählen" end

local meldung, sicht, wahl = {}, {}, {}
-- Breit und flach: So sind Schrift und Knöpfe auch auf dem Handy groß genug.
local function seite(n)
	local t, f = bw_leitet(n) and (sicht[n] or 1) or D.team[n], {}; local function p(...) table.insert(f, (...)) end
	local namen = {}; for i, x in ipairs(TEAMS) do namen[i] = "Team " .. x end
	if not t then
		p("label[0.2,0;" .. e("Welches Team seid ihr?\nAlle aus dem Team wählen dieselbe Farbe.") .. "]")
		for i, x in ipairs(namen) do p(("button[%g,%g;3,0.9;team_%d;%s]"):format((i - 1) % 4 * 3, 1.5 + math.floor((i - 1) / 4), i, e(x))) end
		return table.concat(f)
	end
	p(("label[0,-0.2;%s]"):format(e(("Team %s: noch %d von %d Talern"):format(TEAMS[t], M.rest(t), D.geld))))
	if bw_leitet(n) then
		p("dropdown[0,0.5;3;sicht;" .. table.concat(namen, ",") .. ";" .. t .. ";true]label[3.4,0.35;" .. e("Budget je Team:") .. "]field[3.7,1.35;2,0.8;geld;;" .. D.geld .. "]field_close_on_enter[geld;false]button[5.4,1.07;1.5,0.8;stelle;Setzen]")
		local l = {}; for i, x in ipairs(TEAMS) do local k = #eintraege(i); if k > 0 then table.insert(l, x .. ": " .. M.rest(i) .. " übrig, " .. k .. " Maßnahmen") end end
		p("label[0,1.8;" .. e(#l > 0 and table.concat(l, "\n") or "Noch hat kein Team etwas gebucht.") .. "]")
	else
		p("label[0,0.4;" .. e("Erst buchen, dann bauen. Stell dich dafür an den Ort.") .. "]")
		for i, w in ipairs(DINGE) do p(("button[%g,%g;3.5,0.8;buche_%d;%s]"):format((i - 1) % 2 * 3.4, 1.1 + math.floor((i - 1) / 2) * 0.85, i, e(w[1] .. "  " .. w[2]))) end
	end
	local l = {}; for _, b in ipairs(eintraege(t)) do table.insert(l, e(("%s %d (x %d, z %d)"):format(b.was, b.preis, b.x, b.z))) end
	p("textlist[7,0.9;4.8,3.4;liste;" .. (#l > 0 and table.concat(l, ",") or e("Noch keine Maßnahme")) .. ";" .. (wahl[n] or 0) .. "]button[7,4.5;2.4,0.8;streiche;Streichen]")
	if not bw_leitet(n) then p("button[9.3,4.5;2.7,0.8;wechsel;Anderes Team]") end
	if meldung[n] then p("label[0,5.2;" .. e(core.colorize("#FFC83D", core.wrap_text(meldung[n], 62))) .. "]") end
	return table.concat(f)
end
sfinv.register_page("blattwerk:budget", {title = "Budget",
	get = function(_, sp, k) return sfinv.make_formspec(sp, k, seite(sp:get_player_name()), false, "size[12,5.8]") end,
	on_enter = function(_, sp) meldung[sp:get_player_name()] = nil end,
	on_player_receive_fields = function(_, sp, k, f)
		local n, fehler, gut = sp:get_player_name(), nil, nil; local t = bw_leitet(n) and (sicht[n] or 1) or D.team[n]
		if f.liste then local x = core.explode_textlist_event(f.liste); if x.type == "CHG" or x.type == "DCL" then wahl[n] = x.index end; if not f.streiche then return true end end
		if f.quit then return true end
		if f.streiche then local b = t and eintraege(t)[wahl[n] or 0]; if b then fehler, gut = M.streiche(n, b.i); wahl[n] = nil else fehler = "Tippe zuerst eine Maßnahme in der Liste an." end
		elseif f.stelle or f.key_enter_field == "geld" then fehler, gut = M.stelle(n, f.geld)
		elseif f.wechsel and not bw_leitet(n) then D.team[n] = nil; sichere()
		else
			local getan = false
			for k2 in pairs(f) do local a, i = k2:match("^(%a+)_(%d+)$"); i = tonumber(i); if a == "team" then M.waehle(n, i); getan = true elseif a == "buche" then local p = sp:get_pos(); fehler, gut = M.buche(n, i, math.floor(p.x + .5), math.floor(p.z + .5)); getan = true end end
			if not getan and f.sicht and bw_leitet(n) then local i = tonumber(f.sicht); if i and TEAMS[i] and i ~= sicht[n] then sicht[n] = i; wahl[n] = nil end end
		end
		meldung[n] = fehler or gut; sfinv.set_player_inventory_formspec(sp, k); return true
	end})
core.register_on_leaveplayer(function(sp) local n = sp:get_player_name(); meldung[n], sicht[n], wahl[n] = nil, nil, nil end)
-- Der Rucksack beginnt mit dem Budget, bis das Team gewählt ist.
local start = sfinv.get_homepage_name
function sfinv.get_homepage_name(sp) if not bw_leitet(sp:get_player_name()) and not D.team[sp:get_player_name()] then return "blattwerk:budget" end; return start(sp) end
