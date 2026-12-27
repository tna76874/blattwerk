-- Regeln für die Welt einer Klasse. MIT-Lizenz, wie alles in werkzeuge/luanti außer dem Patch (LGPL 2.1 oder neuer).
-- Wer jemand ist, prüft schon der Treffpunkt. Passwörter gibt es hier nicht, Namen kommen nur aus der Gruppe.
for _, name in ipairs({"setpassword", "clearpassword", "remove_player", "auth_reload", "shutdown", "set", "mods", "last-login"}) do
	if core.registered_chatcommands[name] then core.unregister_chatcommand(name) end
end

-- Lava und Wasser schütten darf nur die Lehrkraft: Sonst ist schnell alles überschwemmt.
local function nur_lehrkraft(name)
	local def = core.registered_items[name]
	if not def or not def.on_place then return end
	local alt = def.on_place
	core.override_item(name, {on_place = function(stapel, spieler, ziel)
		if spieler and spieler:get_player_name() == "lehrkraft" then return alt(stapel, spieler, ziel) end
		return stapel
	end})
end
core.register_on_mods_loaded(function()
	nur_lehrkraft("bucket:bucket_lava")
	nur_lehrkraft("bucket:bucket_water")
	nur_lehrkraft("bucket:bucket_river_water")
end)
