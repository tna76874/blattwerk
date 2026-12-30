-- Eigener Luanti-Server hinter dem Treffpunkt: Rechte für die Lehrkraft und das Klassenbuch, mit dem sie die Klasse im Spiel führt.
-- Konten, die mit „Leitung-“ beginnen, lässt der Treffpunkt nur für die Leitung einer Gruppe zu. Daran hängen hier die Rechte. Das gilt nur für einen
-- Server, den ausschließlich der Treffpunkt erreicht: Überall sonst könnte sich jeder so nennen.
local NIE = {server = true, password = true, privs = true, basic_privs = true} -- Server beenden, Passwörter ändern und Rechte verteilen geht nur am Rechner selbst. Ohne die letzten beiden könnte sich die Leitung das Übrige selbst geben
local lager, F = core.get_mod_storage(), core.formspec_escape
local stand = core.deserialize(lager:get_string("stand")) or {}
stand.steht, stand.nichtbauen, stand.name = stand.steht or {}, stand.nichtbauen or {}, stand.name or {} -- Konto → ja; dazu stand.alle_stehen, stand.keiner_baut, stand.start
local function merke() lager:set_string("stand", core.serialize(stand)) end

core.register_privilege("leitung", {description = "Darf das Klassenbuch benutzen", give_to_singleplayer = false, give_to_admin = true})
local function leitet(n) return core.check_player_privs(n, "leitung") end
local function nenne(n) return stand.name[n] and stand.name[n] .. " (" .. n .. ")" or n end
local function ruht(n) return not leitet(n) and (stand.alle_stehen or stand.steht[n]) end
local function baut_nicht(n) return not leitet(n) and (ruht(n) or stand.keiner_baut or stand.nichtbauen[n]) end

-- ---- Was für alle gilt
local tafeln = {}
local function zeige(spieler, text, sekunden)
	local n = spieler:get_player_name()
	if tafeln[n] then spieler:hud_remove(tafeln[n].id) end
	if not text then tafeln[n] = nil return end
	local t = {id = spieler:hud_add({type = "text", position = {x = .5, y = .22}, text = text, number = 0xFFC83D, size = {x = 2, y = 2}, alignment = {x = 0, y = 0}, z_index = 900})}
	tafeln[n] = t
	if sekunden then core.after(sekunden, function() local s = core.get_player_by_name(n) if s and tafeln[n] == t then s:hud_remove(t.id) tafeln[n] = nil end end) end
end
local stehend = {}
local function wende_an(spieler)
	local n = spieler:get_player_name()
	spieler:set_nametag_attributes({text = stand.name[n] or n})
	if ruht(n) and not stehend[n] then stehend[n] = true spieler:set_physics_override({speed = 0, jump = 0}) zeige(spieler, "Pause: Bitte zuhören")
	elseif not ruht(n) and stehend[n] then stehend[n] = nil spieler:set_physics_override({speed = 1, jump = 1}) zeige(spieler) end
end
local function alle_anwenden() for _, s in ipairs(core.get_connected_players()) do wende_an(s) end end

local geschuetzt = core.is_protected
function core.is_protected(pos, n) return n ~= nil and n ~= "" and baut_nicht(n) or geschuetzt(pos, n) end
local function zum_start(s) local p = stand.start or core.setting_get_pos("static_spawnpoint") if p then s:set_pos(p) end return p end
core.register_on_respawnplayer(function(s) if stand.start then s:set_pos(stand.start) return true end end)
core.register_on_newplayer(function(s) if stand.start then s:set_pos(stand.start) end end)

core.register_on_joinplayer(function(spieler)
	local n = spieler:get_player_name()
	if n:sub(1, 8) == "Leitung-" then
		local rechte = {}
		for recht in pairs(core.registered_privileges) do if not NIE[recht] then rechte[recht] = true end end
		core.set_player_privs(n, rechte)
		local inv = spieler:get_inventory()
		if not inv:contains_item("main", "blattwerk:klassenbuch") then inv:add_item("main", "blattwerk:klassenbuch") end
	end
	wende_an(spieler)
end)
core.register_on_leaveplayer(function(s) local n = s:get_player_name() tafeln[n], stehend[n] = nil, nil end)

-- ---- Klassenbuch
local offen = {} -- Lehrkraft → {wahl = Konto oder nil für alle, leute = Liste, sagt = letzte Meldung}
local MINUTEN = {5, 15, 45, 90}
local function zeichne(n)
	local o = offen[n] or {}
	offen[n], o.leute = o, {}
	for _, s in ipairs(core.get_connected_players()) do local x = s:get_player_name() if not leitet(x) then o.leute[#o.leute + 1] = x end end
	table.sort(o.leute, function(a, b) return nenne(a):lower() < nenne(b):lower() end)
	local zeilen, i = {F("Alle (" .. #o.leute .. ")")}, 1
	for k, x in ipairs(o.leute) do
		if x == o.wahl then i = k + 1 end
		zeilen[#zeilen + 1] = F(nenne(x) .. (ruht(x) and "  [steht]" or baut_nicht(x) and "  [baut nicht]" or ""))
	end
	if i == 1 then o.wahl = nil end
	local w = o.wahl
	local steht, still = stand.alle_stehen or w and stand.steht[w], stand.keiner_baut or w and stand.nichtbauen[w] -- gilt etwas für alle, hebt der Knopf es für alle auf
	local uhr = tonumber(core.settings:get("time_speed")) == 0
	local function k(x, y, b, id, t) return ("button[%s,%s;%s,.8;%s;%s]"):format(x, y, b, id, F(t)) end
	core.show_formspec(n, "blattwerk:klassenbuch", table.concat({
		"formspec_version[4]size[14.5,11.4]no_prepend[]bgcolor[#17324d;both;#00000080]style_type[button;bgcolor=#2f6fb0;textcolor=#ffffff]",
		"style[halt;bgcolor=#ffc83d;textcolor=#17324d]style[raus,zurueck;bgcolor=#b3261e]",
		"label[.4,.5;", F("Klassenbuch"), "]textlist[.4,.9;5.6,9.2;leute;", table.concat(zeilen, ","), ";", i, "]",
		"label[6.4,.5;", F(w and "Für " .. nenne(w) or "Für alle"), "]",
		k(6.4, .9, 3.7, "halt", steht and (w and stand.alle_stehen and "Alle weiter" or "Weiter") or "Anhalten"), k(10.3, .9, 3.7, "bau", still and (w and stand.keiner_baut and "Allen erlauben" or "Bauen erlauben") or "Bauen sperren"),
		k(6.4, 1.9, 3.7, "holen", "Herholen"), k(10.3, 1.9, 3.7, "start", "Zum Startpunkt"),
		w and k(6.4, 2.9, 3.7, "hin", "Hingehen") or "", k(w and 10.3 or 6.4, 2.9, 3.7, "geben", "Gegenstand austeilen"),
		"field[6.4,4.3;5.5,.8;text;", F("Auf den Bildschirm schreiben"), ";]field_close_on_enter[text;false]", k(12.1, 4.3, 1.9, "sagen", "Zeigen"),
		w and "field[6.4,5.6;5.5,.8;name;" .. F("Name über der Figur") .. ";" .. F(stand.name[w] or "") .. "]field_close_on_enter[name;false]" .. k(12.1, 5.6, 1.9, "nennen", "Setzen") or "",
		"label[6.4,6.9;", F(w and "Zurücknehmen, was gebaut wurde" or "Zurücknehmen: links einen Namen wählen"), "]",
		w and "dropdown[6.4,7.1;2.6,.8;minuten;5 Minuten,15 Minuten,45 Minuten,90 Minuten;" .. (o.minuten or 1) .. ";true]" .. k(9.2, 7.1, 2.8, "zurueck", "Zurücknehmen") .. k(12.1, 7.1, 1.9, "raus", "Trennen") or "",
		"label[6.4,8.4;", F("Welt"), "]", k(6.4, 8.6, 1.8, "t6", "Morgen"), k(8.3, 8.6, 1.8, "t12", "Mittag"), k(10.2, 8.6, 1.8, "t19", "Abend"), k(12.1, 8.6, 1.9, "t0", "Nacht"),
		k(6.4, 9.6, 3.7, "uhr", uhr and "Uhr laufen lassen" or "Uhr anhalten"), k(10.3, 9.6, 3.7, "hier", "Startpunkt hierher"),
		"label[.4,10.9;", F(o.sagt or "Austeilen: Nimm den Gegenstand in die Hand, die Menge zählt mit."), "]button_exit[12.1,10.55;1.9,.7;zu;", F("Schließen"), "]",
	}))
end

local function schalte(liste, w, alle) if w and not stand[alle] then stand[liste][w] = not stand[liste][w] or nil else stand[alle] = not stand[alle] or nil stand[liste] = {} end merke() alle_anwenden() end
core.register_on_player_receive_fields(function(spieler, form, f)
	if form ~= "blattwerk:klassenbuch" then return end
	local n = spieler:get_player_name()
	if not leitet(n) or not offen[n] then return true end -- nie dem Browser glauben, was er darf
	local o, wen = offen[n], {}
	o.sagt = nil
	if f.minuten and MINUTEN[tonumber(f.minuten)] then o.minuten = tonumber(f.minuten) end
	if f.leute then local e = core.explode_textlist_event(f.leute) if e.type == "CHG" or e.type == "DCL" then o.wahl = o.leute[e.index - 1] zeichne(n) return true end end
	local w = o.wahl
	for _, x in ipairs(w and {w} or o.leute) do wen[#wen + 1] = core.get_player_by_name(x) end
	if f.quit or f.zu then return true
	elseif f.halt then schalte("steht", w, "alle_stehen")
	elseif f.bau then schalte("nichtbauen", w, "keiner_baut")
	elseif f.holen then
		local p, b = spieler:get_pos(), core.yaw_to_dir(spieler:get_look_horizontal())
		for i, s in ipairs(wen) do s:set_pos(vector.add(p, {x = b.x * 2 + (i % 5 - 2) * .6, y = .5, z = b.z * 2 + (i % 5 - 2) * .6})) end
	elseif f.hin and wen[1] then spieler:set_pos(wen[1]:get_pos())
	elseif f.start then local ok for _, s in ipairs(wen) do ok = zum_start(s) end if not ok then o.sagt = "Setze zuerst unten einen Startpunkt." end
	elseif f.hier then stand.start = vector.round(spieler:get_pos()) merke() o.sagt = "Hier kommen jetzt alle an, die neu dazukommen."
	elseif f.geben then
		local d = spieler:get_wielded_item()
		if d:is_empty() or d:get_name() == "blattwerk:klassenbuch" then o.sagt = "Nimm zuerst in die Hand, was du austeilen willst."
		else for _, s in ipairs(wen) do s:get_inventory():add_item("main", ItemStack(d)) end o.sagt = "Ausgeteilt an " .. #wen .. "." end
	elseif f.nennen and w then local t = (f.name or ""):gsub("%c", " "):trim() stand.name[w] = t ~= "" and t:sub(1, 40) or nil merke() alle_anwenden()
	elseif f.zurueck and w then
		local ok = core.rollback_revert_actions_by("player:" .. w, MINUTEN[o.minuten or 1] * 60)
		o.sagt = ok and "Zurückgenommen." or "Da ließ sich nichts oder nicht alles zurücknehmen."
	elseif f.raus and w then core.kick_player(w, "Deine Lehrkraft hat dich getrennt.") o.wahl = nil
	elseif f.uhr then core.settings:set("time_speed", tonumber(core.settings:get("time_speed")) == 0 and "72" or "0")
	elseif f.t6 then core.set_timeofday(.27) elseif f.t12 then core.set_timeofday(.5) elseif f.t19 then core.set_timeofday(.77) elseif f.t0 then core.set_timeofday(0)
	elseif f.sagen or f.key_enter_field == "text" then local t = (f.text or ""):gsub("%c", " "):trim() if t ~= "" then for _, s in ipairs(wen) do zeige(s, core.wrap_text(t:sub(1, 200), 45), 12) stehend[s:get_player_name()] = nil end o.sagt = "Zu sehen für 12 Sekunden." end
	else return true end
	zeichne(n)
	return true
end)
local function auf(n) if leitet(n) then zeichne(n) return true end return false, "Das Klassenbuch ist für die Lehrkraft." end
core.register_craftitem("blattwerk:klassenbuch", {description = "Klassenbuch", inventory_image = "blattwerk_klassenbuch.png", stack_max = 1, groups = {not_in_creative_inventory = 1},
	on_use = function(_, s) auf(s:get_player_name()) end, on_secondary_use = function(_, s) auf(s:get_player_name()) end, on_place = function(_, s) auf(s:get_player_name()) end, on_drop = function(stapel) return stapel end})
core.register_chatcommand("klasse", {description = "Klassenbuch öffnen", privs = {leitung = true}, func = auf})
