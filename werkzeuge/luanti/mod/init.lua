-- Regeln und Verwaltung für die Welt einer Klasse. MIT-Lizenz, wie alles in werkzeuge/luanti außer dem Patch (LGPL 2.1 oder neuer).
-- Wer jemand ist, prüft schon der Treffpunkt. Passwörter gibt es hier nicht, Namen kommen nur aus der Gruppe.
-- Sperren und Rechte bestimmt allein die Ordnung der Lehrkraft (siehe unten). Befehle, die daran vorbei arbeiten, gibt es nicht:
-- /ban sperrt Adressen, die hier wechseln, und träfe die falsche Person. /msg und /me gingen am ausgeschalteten Chat vorbei.
for _, name in ipairs({"setpassword", "clearpassword", "remove_player", "auth_reload", "shutdown", "set", "mods", "last-login", "ban", "unban", "grant", "grantme", "revoke", "revokeme", "msg", "me"}) do
	if core.registered_chatcommands[name] then core.unregister_chatcommand(name) end
end

local LEITUNG = "lehrkraft"
local lager = core.get_mod_storage()

-- Lava und Wasser schütten darf nur die Lehrkraft: Sonst ist schnell alles überschwemmt.
local function nur_lehrkraft(name)
	local def = core.registered_items[name]
	if not def or not def.on_place then return end
	local alt = def.on_place
	core.override_item(name, {on_place = function(stapel, spieler, ziel)
		if spieler and spieler:get_player_name() == LEITUNG then return alt(stapel, spieler, ziel) end
		return stapel
	end})
end
core.register_on_mods_loaded(function()
	-- Die Lehrkraft darf alles. Luanti nimmt sonst einiges aus, etwa Uhrzeit und Teleport.
	for _, recht in pairs(core.registered_privileges) do recht.give_to_admin = true end
	nur_lehrkraft("bucket:bucket_lava")
	nur_lehrkraft("bucket:bucket_water")
	nur_lehrkraft("bucket:bucket_river_water")
end)

-- ---- Die Ordnung: was dauerhaft gilt. Sie kommt unterschrieben von der Lehrkraft und wird bei jeder Änderung ganz neu geschickt.
local ordnung = {halt = false, bauen = true, fliegen = core.settings:get_bool("creative_mode"), zeit = "", gruss = "", stumm = {}, gesperrt = {}, nichtbauen = {}, gebiete = {}}
local tafeln = {} -- Name -> { halt = Nummer, ruf = Nummer }

local function hat(liste, name)
	for _, n in ipairs(liste or {}) do if n == name then return true end end
	return false
end

local function tafel(spieler, art, text)
	local t = tafeln[spieler:get_player_name()] or {}
	tafeln[spieler:get_player_name()] = t
	if t[art] then spieler:hud_remove(t[art]); t[art] = nil end
	if text and text ~= "" then
		t[art] = spieler:hud_add({type = "text", position = {x = 0.5, y = art == "halt" and 0.4 or 0.2}, alignment = {x = 0, y = 0}, scale = {x = 100, y = 100},
			size = {x = 2, y = 2}, number = art == "halt" and 0xFFC83D or 0xFFFFFF, text = text, z_index = 900})
	end
end

local function wende_an(spieler)
	local name = spieler:get_player_name()
	if name == LEITUNG then return end
	if hat(ordnung.gesperrt, name) then core.kick_player(name, "Deine Lehrkraft hat dich für diese Welt gesperrt. Im Reiter Luanti steht, wie es weitergeht."); return end
	local rechte = {shout = true, home = true}
	if ordnung.bauen and not ordnung.halt and not hat(ordnung.nichtbauen, name) then rechte.interact = true end
	if ordnung.fliegen then rechte.fly = true; rechte.fast = true end
	core.set_player_privs(name, rechte)
	local steht = spieler:get_meta():get_string("blattwerk_halt") == "1"
	if ordnung.halt ~= steht then
		spieler:set_physics_override(ordnung.halt and {speed = 0, jump = 0} or {speed = 1, jump = 1})
		spieler:get_meta():set_string("blattwerk_halt", ordnung.halt and "1" or "")
	elseif ordnung.halt then spieler:set_physics_override({speed = 0, jump = 0}) end
	tafel(spieler, "halt", ordnung.halt and "Pause: Schau bitte zu deiner Lehrkraft." or nil)
end

core.register_on_joinplayer(function(spieler)
	tafeln[spieler:get_player_name()] = {}
	wende_an(spieler)
	if ordnung.gruss ~= "" then core.chat_send_player(spieler:get_player_name(), ordnung.gruss) end
end)
core.register_on_leaveplayer(function(spieler) tafeln[spieler:get_player_name()] = nil end)

-- ---- Schutzgebiete: Quadrat um einen Punkt, von ganz unten bis ganz oben
local function gebiet_an(pos)
	for _, g in ipairs(ordnung.gebiete) do
		if math.abs(pos.x - g.x) <= g.r and math.abs(pos.z - g.z) <= g.r then return g end
	end
end
local alt_geschuetzt = core.is_protected
function core.is_protected(pos, name)
	if name ~= LEITUNG then
		for _, g in ipairs(ordnung.gebiete) do
			if math.abs(pos.x - g.x) <= g.r and math.abs(pos.z - g.z) <= g.r and not hat(g.darf, name) then return true end
		end
	end
	return alt_geschuetzt(pos, name)
end
core.register_on_protection_violation(function(pos, name)
	local g = gebiet_an(pos)
	if g and name ~= "" then core.chat_send_player(name, "„" .. g.name .. "“ ist geschützt.") end
end)

-- ---- Verlauf: wer wo was gesetzt und abgebaut hat. Er liegt in der Welt, in Seiten zu 200 Zeilen, damit beim Sichern nur die letzte wandert.
local JE_SEITE, SEITEN = 200, 50
local seiten, nr, geaendert = {}, lager:get_int("seite"), false
for i = math.max(0, nr - SEITEN + 1), nr do
	local s = lager:get_string("v" .. i % SEITEN)
	seiten[i] = s ~= "" and core.parse_json(s) or {}
end
local function merke(name, pos, alt, neu)
	if #seiten[nr] >= JE_SEITE then
		lager:set_string("v" .. nr % SEITEN, core.write_json(seiten[nr]))
		nr = nr + 1
		seiten[nr] = {}
		seiten[nr - SEITEN] = nil
		lager:set_int("seite", nr)
	end
	table.insert(seiten[nr], {os.time(), name, pos.x, pos.y, pos.z, alt.name, alt.param2 or 0, neu.name, neu.param2 or 0})
	geaendert = true
end
local function lege_ab()
	if geaendert then lager:set_string("v" .. nr % SEITEN, core.write_json(seiten[nr])); geaendert = false end
end
local function immer() lege_ab(); core.after(5, immer) end
core.after(5, immer)
core.register_on_shutdown(lege_ab)
core.register_on_dignode(function(pos, alt, spieler)
	if spieler and spieler:is_player() then merke(spieler:get_player_name(), pos, alt, core.get_node(pos)) end
end)
core.register_on_placenode(function(pos, neu, spieler, alt)
	if spieler and spieler:is_player() then merke(spieler:get_player_name(), pos, alt or {name = "air"}, core.get_node(pos)) end
end)
--- Vom Neuesten zum Ältesten. f gibt true zurück, wenn die Zeile gelöscht werden soll, false zum Aufhören.
local function rueckwaerts(f)
	for i = nr, math.max(0, nr - SEITEN + 1), -1 do
		local s = seiten[i] or {}
		for k = #s, 1, -1 do if f(s[k]) == false then return end end
	end
end
local function heisst(name)
	local d = core.registered_items[name]
	local t = d and d.description or ""
	if t == "" then return name end
	return (core.strip_colors(core.get_translated_string("de", t)):gsub("\n.*", ""))
end
local LEER = {air = true, ["default:water_flowing"] = true, ["default:river_water_flowing"] = true, ["default:water_source"] = true, ["default:river_water_source"] = true}

-- ---- Aufträge der Lehrkraft. Sie kommen über das Programm, nicht über den Chat: Nur es kann eine Nachricht ohne Namen schicken.
local merkwort = nil
local function gib(t) if merkwort then print("BW1 " .. merkwort .. " " .. core.write_json(t)) end end
local function runde(p) return {x = math.floor(p.x + 0.5), y = math.floor(p.y + 0.5), z = math.floor(p.z + 0.5)} end
local function leute(x)
	if x.n == "*" then
		local l = {}
		for _, s in ipairs(core.get_connected_players()) do if s:get_player_name() ~= LEITUNG then table.insert(l, s) end end
		return l
	end
	local s = core.get_player_by_name(tostring(x.n))
	if not s then error({t = x.n .. " ist gerade nicht in der Welt."}) end
	return {s}
end
local function ich()
	local s = core.get_player_by_name(LEITUNG)
	if not s then error({t = "Dafür musst du selbst in der Welt sein."}) end
	return s
end
local function start_ort() return core.string_to_pos(core.settings:get("static_spawnpoint") or "") end

local tu = {}
function tu.los(x) merkwort = tostring(x.merkwort) end
function tu.ordnung(x)
	local vorher = ordnung
	ordnung = x.o
	for _, k in ipairs({"stumm", "gesperrt", "nichtbauen", "gebiete"}) do ordnung[k] = ordnung[k] or {} end
	ordnung.gruss = ordnung.gruss or ""
	if ordnung.zeit == "laeuft" then core.settings:set("time_speed", "48") elseif ordnung.zeit == "steht" then core.settings:set("time_speed", "0") end
	core.settings:set("static_spawnpoint", ordnung.start and core.pos_to_string(ordnung.start) or "")
	bw_staat.halt = ordnung.halt
	bw_staat.richte(ordnung.staat)
	for _, s in ipairs(core.get_connected_players()) do wende_an(s) end
	if vorher.halt and not ordnung.halt then core.chat_send_all("Es geht weiter.") end
end
function tu.lage()
	local l = {}
	for _, s in ipairs(core.get_connected_players()) do
		local p, i = runde(s:get_pos()), core.get_player_information(s:get_player_name()) or {}
		table.insert(l, {n = s:get_player_name(), x = p.x, y = p.y, z = p.z, hp = s:get_hp(), ms = math.floor((i.avg_rtt or 0) * 1000)})
	end
	return {spieler = l, uhr = core.get_timeofday() * 24, lag = core.get_server_max_lag() or 0, seit = core.get_server_uptime()}
end
function tu.raus(x) core.kick_player(leute(x)[1]:get_player_name(), "Deine Lehrkraft hat dich aus der Welt geschickt.") end
function tu.holen(x)
	local p = ich():get_pos()
	local l = leute(x)
	for i, s in ipairs(l) do -- im Kreis, damit nicht alle ineinander stehen
		local w = 2 * math.pi * i / #l
		local ziel = {x = p.x + 1.5 * math.cos(w), y = p.y, z = p.z + 1.5 * math.sin(w)}
		local d = core.registered_nodes[core.get_node(ziel).name]
		s:set_pos(d and not d.walkable and ziel or p)
	end
	return {t = #l == 1 and "1 Person ist bei dir." or #l .. " Personen sind bei dir."}
end
function tu.hin(x) ich():set_pos(leute(x)[1]:get_pos()) end
function tu.zumstart(x)
	local l, p = leute(x), start_ort() or rawget(_G, "spawn") and spawn.get_default_pos and spawn.get_default_pos()
	if not p then
		local y = core.get_spawn_level(0, 0)
		if not y then error({t = "Lege zuerst einen Startpunkt fest."}) end
		p = {x = 0, y = y, z = 0}
	end
	for _, s in ipairs(l) do s:set_pos(p) end
end
function tu.heilen(x) for _, s in ipairs(leute(x)) do s:set_hp(20); s:set_breath(10) end end
function tu.leeren(x)
	for _, s in ipairs(leute(x)) do local i = s:get_inventory(); for _, liste in ipairs({"main", "craft"}) do i:set_list(liste, {}) end end
end
function tu.geben(x)
	local was, zahl = core.registered_aliases[x.was] or tostring(x.was), math.max(1, math.min(999, math.floor(tonumber(x.zahl) or 1)))
	if not core.registered_items[was] or was == "" then error({t = "Das gibt es in dieser Welt nicht."}) end
	local voll = 0
	for _, s in ipairs(leute(x)) do if not s:get_inventory():add_item("main", ItemStack(was .. " " .. zahl)):is_empty() then voll = voll + 1 end end
	if voll > 0 then return {t = "Bei " .. voll .. " war der Rucksack voll."} end
end
function tu.dinge()
	local l = {}
	for name, d in pairs(core.registered_items) do
		if name ~= "" and d.description ~= "" and ((d.groups or {}).not_in_creative_inventory ~= 1 or d._bw_verborgen) and not name:find("^stairs:") then table.insert(l, {name, heisst(name)}) end
	end
	table.sort(l, function(a, b) return a[2] < b[2] end)
	return {dinge = l}
end
function tu.uhr(x) core.set_timeofday(math.max(0, math.min(23.99, tonumber(x.h) or 12)) / 24) end
function tu.ruf(x)
	local t = tostring(x.t):gsub("[%c]", " ")
	core.chat_send_all("Lehrkraft: " .. t)
	for _, s in ipairs(core.get_connected_players()) do
		local n = s:get_player_name()
		tafel(s, "ruf", core.wrap_text(t, 45))
		local meine = tafeln[n].ruf
		core.after(12, function() local da = core.get_player_by_name(n); if da and tafeln[n] and tafeln[n].ruf == meine then tafel(da, "ruf") end end)
	end
end
function tu.aufraeumen()
	local n = 0
	for _, o in pairs(core.luaentities) do if o.name == "__builtin:item" and o.object then o.object:remove(); n = n + 1 end end
	return {t = n == 0 and "Es lag nichts herum." or n .. " Gegenstände entfernt."}
end
function tu.ort() return {ort = runde(ich():get_pos())} end
--- Je Person, was in den letzten Minuten geschah, oder alles rund um die Lehrkraft.
function tu.verlauf(x)
	local ab, l, zahl = os.time() - 60 * (tonumber(x.minuten) or 60), {}, {}
	local hier = x.hier and runde(ich():get_pos())
	rueckwaerts(function(z)
		if not hier and z[1] < ab then return false end
		if hier and (math.abs(z[3] - hier.x) > 4 or math.abs(z[4] - hier.y) > 4 or math.abs(z[5] - hier.z) > 4) then return end
		if x.n and z[2] ~= x.n then return end
		local weg = LEER[z[8]] == true
		zahl[z[2]] = zahl[z[2]] or {n = z[2], gesetzt = 0, weg = 0}
		local k = weg and "weg" or "gesetzt"
		zahl[z[2]][k] = zahl[z[2]][k] + 1
		if #l < 60 then table.insert(l, {t = z[1], n = z[2], x = z[3], y = z[4], z = z[5], weg = weg, was = heisst(weg and z[6] or z[8])}) end
	end)
	local s = {}
	for _, z in pairs(zahl) do table.insert(s, z) end
	table.sort(s, function(a, b) return a.weg + a.gesetzt > b.weg + b.gesetzt end)
	return {zeilen = l, summen = s}
end
--- Nimmt zurück, was eine Person in den letzten Minuten gebaut und abgebaut hat. Hat inzwischen jemand anderes dort gebaut, bleibt das stehen.
function tu.zurueck(x, antworte)
	local ab, l = os.time() - 60 * (tonumber(x.minuten) or 10), {}
	rueckwaerts(function(z) if z[1] < ab then return false end; if z[2] == x.n and not z.fort then table.insert(l, z) end end)
	local i, gut = 0, 0
	local function weiter()
		for _ = 1, 200 do
			i = i + 1
			local z = l[i]
			if not z then
				for k, s in pairs(seiten) do
					local neu = {}
					for _, y in ipairs(s) do if not y.fort then table.insert(neu, y) end end
					if #neu < #s then seiten[k] = neu; lager:set_string("v" .. k % SEITEN, core.write_json(neu)) end
				end
				antworte({t = #l == 0 and "In dieser Zeit hat " .. x.n .. " nichts verändert." or gut .. " von " .. #l .. " Änderungen zurückgenommen." .. (gut < #l and " Beim Rest hat inzwischen jemand anderes gebaut." or "")})
				return
			end
			local p = {x = z[3], y = z[4], z = z[5]}
			core.load_area(p)
			local jetzt = core.get_node(p).name
			if core.registered_nodes[z[6]] and (jetzt == z[8] or LEER[jetzt] and LEER[z[8]]) then
				core.set_node(p, {name = z[6], param2 = z[7]})
				local oben = {x = p.x, y = p.y + 1, z = p.z}
				if core.get_node(oben).name == "doors:hidden" then core.remove_node(oben) end
				gut = gut + 1
			end
			z.fort = true
		end
		core.after(0, weiter)
	end
	weiter()
	return false
end
function tu.staatlage() return bw_staat.stand() end
function tu.staat(x) local fehler = bw_staat.leite(x); if fehler then error({t = fehler}) end end
--- Ein Befehl wie im Chat. Was er der Lehrkraft schreibt, kommt als Antwort zurück, auch wenn sie nicht in der Welt ist.
function tu.befehl(x)
	local name, rest = tostring(x.t):match("^/?(%S+)%s*(.*)$")
	local b = name and core.registered_chatcommands[name]
	if not b then error({t = "Diesen Befehl gibt es nicht. „help all“ zeigt alle."}) end
	local zeilen, alt = {}, core.chat_send_player
	core.chat_send_player = function(n, t) if n == LEITUNG then table.insert(zeilen, t) else return alt(n, t) end end
	-- War die Lehrkraft noch nie in dieser Welt, kennt das Spiel ihre Rechte nicht. Dass der Auftrag von ihr kommt, ist schon geprüft.
	local pruefe, rechte = core.check_player_privs, core.get_player_privs
	core.get_player_privs = function(n) if n ~= LEITUNG then return rechte(n) end; local l = {}; for k in pairs(core.registered_privileges) do l[k] = true end; return l end
	core.check_player_privs = function(n, ...) if n == LEITUNG then return true, {} end return pruefe(n, ...) end
	local gut, ok, text = pcall(b.func, LEITUNG, rest)
	core.chat_send_player, core.check_player_privs, core.get_player_privs = alt, pruefe, rechte
	if not gut then error({t = "Der Befehl hat nicht geklappt. Manche brauchen dich in der Welt."}) end
	if text then table.insert(zeilen, text) end
	return {t = core.strip_colors(core.get_translated_string("de", table.concat(zeilen, "\n"))):sub(1, 8000), schlimm = ok == false}
end

core.register_on_chat_message(function(name, text)
	if name ~= "" then
		if text:sub(1, 1) == "/" then return end
		if hat(ordnung.stumm, name) or ordnung.halt and name ~= LEITUNG then core.chat_send_player(name, "Du kannst gerade nicht schreiben."); return true end
		gib({chat = {n = name, t = text}})
		return
	end
	local x = core.parse_json(text)
	if type(x) ~= "table" or not tu[x.tu] then return true end
	local function antworte(w) w = w or {}; w.nr = x.nr; w.ok = true; gib(w) end
	local gut, w = pcall(tu[x.tu], x, antworte)
	if not gut then
		if type(w) ~= "table" then core.log("error", "[blattwerk] " .. tostring(w)) end
		gib({nr = x.nr, ok = false, t = type(w) == "table" and w.t or "Das hat im Spiel nicht geklappt."})
	elseif w ~= false then antworte(w) end
	return true
end)

dofile(core.get_modpath(core.get_current_modname()) .. "/aussehen.lua")
dofile(core.get_modpath(core.get_current_modname()) .. "/welten.lua")
dofile(core.get_modpath(core.get_current_modname()) .. "/staat.lua")
dofile(core.get_modpath(core.get_current_modname()) .. "/rathaus.lua")
