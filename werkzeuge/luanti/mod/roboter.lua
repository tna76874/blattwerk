-- Der Bauroboter: Je Bauplatz steht einer, gebaut wird nur mit ihm. Das Programm (Blöcke, Python oder Struktogramm) läuft in der Seite neben dem Spiel (src/luanti/editor.ts).
-- Hierher kommen nur einzelne Schritte, je ein Zeichen. Jeder wird geprüft, wie das Setzen von Hand auch: Platz, Rechte, Pause.
local R = {}
bw_roboter = R
if bw_welten.modus ~= "bauroboter" then return end
local B, HOCH, STAU = 8, 20, 6000
-- Dieselben Zeichen wie in src/luanti/bauwelt.ts
local BLOCK = {R = "wool:red", B = "wool:blue", G = "wool:yellow", U = "wool:green", W = "wool:white", S = "wool:black", O = "wool:orange", L = "wool:violet", T = "wool:cyan", P = "wool:pink", C = "default:glass", H = "default:wood", Q = "default:stonebrick", Z = "default:brick", M = "default:meselamp"}
local ZEICHEN = {}; for c, k in pairs(BLOCK) do ZEICHEN[k] = c end
local TEAMS = {"Rot", "Blau", "Gelb", "Grün", "Orange", "Lila", "Türkis", "Rosa"}
local DX, DZ = {[0] = 0, 1, 0, -1}, {[0] = 1, 0, -1, 0}
local BEISPIEL = "for i in range(5):\n    setze('rot')\n    vor()\n"
local lager = core.get_mod_storage()
local alle, offen, zuletzt = {}, {}, {} -- Nummer des Platzes -> Roboter; Name -> Nummer, solange der Editor offen ist; Name -> zuletzt geöffnet (das Programm läuft auch mit geschlossenem Editor weiter)
R.alle = alle
for i, p in ipairs(bw_welten.plaetze) do local t = lager:get_string("robo" .. i); alle[i] = {i = i, p = p, a = 0, v = 0, h = 1, d = 0, text = t ~= "" and t or BEISPIEL, folge = "", n = 0, wer = "", ruhe = 0} end
-- a: Felder nach rechts, v: Felder nach hinten, beide ab der Ecke vorn links. h: Schicht, in die er setzt. Er selbst schwebt eine darüber.
local function ort(r, h, a, v) return {x = r.p.x - r.p.r + (a or r.a), y = B + (h or r.h + 1), z = r.p.z - r.p.r + (v or r.v)} end
local baut = core.is_protected
function core.is_protected(pos, name) if bw_leitet(name) then return baut(pos, name) end; return true end -- Von Hand baut hier niemand.
core.register_on_protection_violation(function(_, name) if name ~= "" then core.chat_send_player(name, "Hier baut nur der Roboter. Öffne ihn oben mit „Roboter“.") end end)
local function darf(r, n) return bw_leitet(n) or not baut({x = r.p.x, y = B + 1, z = r.p.z}, n) end
local function leer(k) local d = core.registered_nodes[k]; return d ~= nil and (k == "air" or d.buildable_to == true) end
local function setze(r, pos, k) local alt = core.get_node(pos); if alt.name == k then return end; core.set_node(pos, {name = k}); bw_merke(r.wer, pos, alt, {name = k}) end
local function heisst(r) return "Team " .. (TEAMS[r.i] or r.i) end
local function lebt(r) return r.obj and r.obj:get_pos() and true or false end
local function zeig_figur(r) if lebt(r) then r.obj:move_to(ort(r), true); r.obj:set_yaw(-r.d * math.pi / 2) end end

--- Ein Schritt. Gibt einen Fehlertext zurück, wenn er nicht geht.
local function schritt(r, c)
	if c == "l" then r.d = (r.d + 3) % 4 elseif c == "r" then r.d = (r.d + 1) % 4
	elseif BLOCK[c] then setze(r, ort(r, r.h), BLOCK[c]) elseif c == "n" then setze(r, ort(r, r.h), "air")
	else
		local a, v, h = r.a, r.v, r.h
		if c == "h" then h = h + 1 elseif c == "t" then h = h - 1 else local m = c == "z" and -1 or 1; a, v = a + DX[r.d] * m, v + DZ[r.d] * m end
		if a < 0 or v < 0 or a > 2 * r.p.r or v > 2 * r.p.r or h < 1 or h > HOCH then return "Hier endet euer Platz." end
		if not leer(core.get_node(ort(r, h + 1, a, v)).name) then return "Da ist ein Block im Weg." end
		r.a, r.v, r.h = a, v, h
	end
end
local function wartet(r) return #r.folge - r.n end
local function halt(r) r.folge, r.n = "", 0 end
local function zum_start(r) halt(r); r.a, r.v, r.h, r.d = 0, 0, 1, 0; zeig_figur(r) end

-- ---- Aufträge aus dem Editor. x.n steht fest: Der Treffpunkt setzt den Namen, nie der Editor.
local ZU = "formspec_version[6]size[1,1]no_prepend[]bgcolor[#00000000;neither]"
local function oeffne(n, r)
	offen[n], zuletzt[n] = r.i, r.i
	-- Ein leeres, durchsichtiges Fenster: So gibt das Spiel die Maus frei, und Esc schließt wie bei jedem anderen Fenster.
	core.show_formspec(n, "blattwerk:roboter", ZU); bw_ruf({robo = "auf", n = n})
end
local function meiner(n) -- der eigene, sonst der nächste, den man steuern darf
	local sp, gut, weit = core.get_player_by_name(n), nil, 1e9; if not sp then return end
	for _, r in ipairs(alle) do if darf(r, n) then local w = vector.distance(sp:get_pos(), ort(r)); if w < weit then gut, weit = r, w end end end
	return gut
end
local function andere(r, n) local l = {}; for m, i in pairs(offen) do if i == r.i and m ~= n and not bw_leitet(m) then table.insert(l, bw_nenne(m)) end end; table.sort(l); return l end
local tu = {}
function tu.auf(n) local r = meiner(n); if not r then error({t = "Du hast hier noch keinen Bauplatz. Frag deine Lehrkraft."}) end; oeffne(n, r) end
function tu.zu(n) if offen[n] then offen[n] = nil; core.close_formspec(n, "blattwerk:roboter") end end
function tu.stand(n, r) return {team = heisst(r), text = r.text, andere = andere(r, n), wartet = wartet(r)} end
function tu.karte(n, r)
	local l, z = {}, "0123456789abcdefghijklmnopqrstuvwxyz"; core.load_area(ort(r, 1, 0, 0), ort(r, HOCH, 2 * r.p.r, 2 * r.p.r))
	local s = 2 * r.p.r; for h = 1, HOCH do for a = 0, s do for v = 0, s do local k = core.get_node(ort(r, h, a, v)).name; if not leer(k) then table.insert(l, z:sub(a + 1, a + 1) .. z:sub(h + 1, h + 1) .. z:sub(v + 1, v + 1) .. (ZEICHEN[k] or "?")) end end end end
	local t = tu.stand(n, r); t.seite = s + 1; t.bloecke = table.concat(l); return t
end
function tu.text(n, r, x) if type(x.text) == "string" and #x.text <= 8000 then r.text = x.text; lager:set_string("robo" .. r.i, x.text) end end
local function frei(n, r) if not bw_leitet(n) and bw_ruht(n) then error({t = "Gerade ist Pause."}) end; if r.wer ~= n and (wartet(r) > 0 or r.ruhe > 0) then error({t = bw_nenne(r.wer) .. " lässt den Roboter gerade laufen."}) end end
function tu.los(n, r) frei(n, r); if r.wer == n then while wartet(r) > 0 do r.n = r.n + 1; if schritt(r, r.folge:sub(r.n, r.n)) then break end end end; zum_start(r); r.wer = n; r.ruhe = 5; r.fehler = nil end
function tu.folge(n, r, x)
	frei(n, r); if r.wer ~= n then error({t = "Drücke noch einmal auf Start."}) end
	if r.fehler then local f = r.fehler; r.fehler = nil; error({t = f}) end
	local f = tostring(x.f); if #f > 1000 or f:find("[^vzhtlrn" .. "RBGUWSOLTPCHQZM" .. "]") or wartet(r) + #f > STAU then error({t = "Diese Schritte kann der Roboter nicht lesen."}) end
	r.folge = r.folge:sub(r.n + 1) .. f; r.n = 0; r.ruhe = 5; return {wartet = wartet(r)}
end
function tu.halt(n, r) if r.wer == n or bw_leitet(n) then halt(r); r.ruhe = 0 end end
function tu.leeren(n, r)
	frei(n, r); r.wer = n; local s = 2 * r.p.r; core.load_area(ort(r, 1, 0, 0), ort(r, HOCH, s, s)); for h = 1, HOCH do for a = 0, s do for v = 0, s do local q = ort(r, h, a, v); if core.get_node(q).name ~= "air" then setze(r, q, "air") end end end end
	zum_start(r)
end
--- Vor den Platz, mit Blick zur Ecke, an der er startet.
function tu.hin(n, r) if not bw_leitet(n) and bw_ruht(n) then error({t = "Gerade ist Pause."}) end; local sp = core.get_player_by_name(n); if sp then sp:set_pos({x = r.p.x, y = B + 1, z = r.p.z - r.p.r - 7}); sp:set_look_horizontal(.35); sp:set_look_vertical(0) end end
function R.tu(x)
	local n, f = tostring(x.n), tu[x.was]; if not f or not core.get_player_by_name(n) then error({t = "Dafür musst du in der Welt sein."}) end
	if x.was == "auf" or x.was == "zu" then return f(n) end
	local r = alle[zuletzt[n] or 0]; if not r then error({t = "Öffne den Roboter noch einmal."}) end; if not darf(r, n) then error({t = "Das ist der Roboter von " .. heisst(r) .. "."}) end
	return f(n, r, x)
end
core.register_on_player_receive_fields(function(sp, form, f)
	if form ~= "blattwerk:roboter" then return end
	local n = sp:get_player_name(); if f.quit and offen[n] then offen[n] = nil; bw_ruf({robo = "zu", n = n}) end; return true
end)
core.register_on_leaveplayer(function(sp) offen[sp:get_player_name()] = nil end)

-- Den Roboter soll man auch vom Rand des Platzes aus anklicken können.
core.register_on_mods_loaded(function() core.override_item("", {range = 16}) end)
-- Gebaut wird nicht von Hand, also braucht es unten auch keine Leiste mit Dingen.
core.register_on_joinplayer(function(sp) if not bw_leitet(sp:get_player_name()) then sp:hud_set_flags({hotbar = false, wielditem = false}) end end)

-- ---- Die Figur
local function klick(self, sp)
	local r = alle[self.i or 0]; if not r or not sp or not sp:is_player() then return end; local n = sp:get_player_name()
	if darf(r, n) then oeffne(n, r) else core.chat_send_player(n, "Das ist der Roboter von " .. heisst(r) .. ". Deiner öffnet sich oben mit „Roboter“.") end
end
core.register_entity("blattwerk:roboter", {
	initial_properties = {visual = "cube", visual_size = {x = .85, y = .85, z = .85}, physical = false, static_save = false, glow = 6, nametag_color = "#FFC83D", nametag_bgcolor = "#17324DCC", selectionbox = {-.45, -.45, -.45, .45, .45, .45}, infotext = "Programmieren: antippen, rechte Maustaste oder F9",
		textures = {"blattwerk_tablet_seite.png", "blattwerk_tablet_seite.png", "blattwerk_tablet_seite.png", "blattwerk_tablet_seite.png", "blattwerk_tablet.png", "blattwerk_tablet_seite.png"}},
	on_activate = function(self, daten) self.i = tonumber(daten); if not alle[self.i or 0] or lebt(alle[self.i]) then self.object:remove() end end,
	on_rightclick = klick, on_punch = function(self, sp) klick(self, sp); return true end,
})
local zeit = 0
core.register_globalstep(function(dt)
	zeit = zeit + dt; local pruefe = zeit > 1; if pruefe then zeit = 0 end
	for _, r in ipairs(alle) do
		if pruefe and not lebt(r) then
			local da = false; for _, sp in ipairs(core.get_connected_players()) do if vector.distance(sp:get_pos(), ort(r)) < 45 then da = true end end
			if da then r.obj = nil; r.obj = core.add_entity(ort(r), "blattwerk:roboter", tostring(r.i)); if r.obj then r.obj:set_yaw(-r.d * math.pi / 2); r.obj:set_properties({nametag = heisst(r)}) end end
		end
		if r.ruhe > 0 then r.ruhe = r.ruhe - dt end
		if wartet(r) > 0 and (bw_leitet(r.wer) or not bw_ruht(r.wer)) then
			-- Er holt auf, wenn viele Schritte warten, bleibt aber sichtbar in Bewegung.
			core.load_area(ort(r)); for _ = 1, math.max(1, math.ceil(wartet(r) / 60)) do r.n = r.n + 1; local f = schritt(r, r.folge:sub(r.n, r.n)); if f then r.fehler = f; halt(r); break end; if wartet(r) == 0 then break end end
			zeig_figur(r)
		end
	end
end)

-- Der Rucksack ist hier leer: Er zeigt nur, wie man zum Roboter kommt. Die Lehrkraft behält alles.
sfinv.register_page("blattwerk:roboter", {title = "Roboter",
	get = function(_, sp, kontext) return sfinv.make_formspec(sp, kontext, "label[0.4,0.6;" .. core.formspec_escape("Dein Team baut mit einem Roboter. Er steht auf eurem Platz.\nZum Programmieren drückst du oben auf „Roboter“.\nOder du klickst ihn mit der rechten Maustaste an.") .. "]button[0.4,2.4;4,1;hin;Zum Roboter gehen]", false) end,
	on_player_receive_fields = function(_, sp, _, f) if f.hin then local n = sp:get_player_name(); local r = meiner(n); if r then core.close_formspec(n, ""); pcall(tu.hin, n, r) end; return true end end})
core.register_on_mods_loaded(function()
	for name, s in pairs(sfinv.pages) do if name ~= "blattwerk:roboter" then local alt = s.is_in_nav; s.is_in_nav = function(self, sp, ...) if not bw_leitet(sp:get_player_name()) then return false end; return alt == nil or alt(self, sp, ...) end end end
	local alt = sfinv.get_homepage_name; function sfinv.get_homepage_name(sp) if not bw_leitet(sp:get_player_name()) then return "blattwerk:roboter" end; return alt(sp) end
end)
