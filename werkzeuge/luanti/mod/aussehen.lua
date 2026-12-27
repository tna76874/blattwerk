-- Das Aussehen von Blattwerk: Figuren, Fenster, Leiste, Himmel und ein paar eigene Blöcke. Die Bilder zeichnet ../aussehen/gestalt.py.
local LEITUNG = "lehrkraft"
local HEMDEN = {"blau", "rot", "gruen", "gelb", "lila", "orange", "tuerkis", "rosa"}

local fenster = "bgcolor[#17324D99;true]listcolors[#FFFFFF24;#FFC83D70;#FFFFFF38;#17324D;#FFFFFF]" ..
	"background9[5,5;1,1;gui_formbg.png;true;14]" ..
	"style_type[button,button_exit,image_button,image_button_exit;border=false;bgimg=blattwerk_knopf.png;bgimg_middle=10;textcolor=#FFFFFF]" ..
	"style_type[button:hovered,button_exit:hovered,image_button:hovered,image_button_exit:hovered,button:focused,button_exit:focused;bgimg=blattwerk_knopf_an.png]" ..
	"style_type[button:pressed,button_exit:pressed,image_button:pressed;bgimg=blattwerk_knopf_gelb.png;textcolor=#17324D]" ..
	"style_type[label,vertlabel,checkbox;textcolor=#FFFFFF]"

-- Jeder Name bekommt immer dieselbe Farbe, damit man sich wiederfindet. Die Lehrkraft ist das Tablet.
local function hemd(name)
	local n = 7
	for i = 1, #name do n = (n * 31 + name:byte(i)) % 65521 end
	return HEMDEN[n % #HEMDEN + 1]
end

-- Wie die Lehrkraft heißt, steht in der Ordnung (init.lua). Ihr Spielname bleibt immer derselbe.
function bw_schild(spieler)
	local chef = spieler:get_player_name() == LEITUNG
	if chef and bw_unsichtbar then spieler:set_nametag_attributes({text = "", color = {a = 0, r = 0, g = 0, b = 0}, bgcolor = false}); return end
	spieler:set_nametag_attributes({text = bw_nenne(spieler:get_player_name()), color = chef and "#17324D" or "#FFFFFF", bgcolor = chef and "#FFC83DEE" or "#17324DCC"})
end

core.register_on_joinplayer(function(spieler)
	local name = spieler:get_player_name()
	spieler:set_formspec_prepend(fenster)
	spieler:hud_set_hotbar_image("gui_hotbar.png")
	spieler:hud_set_hotbar_selected_image("gui_hotbar_selected.png")
	player_api.set_textures(spieler, {"blattwerk_figur_" .. (name == LEITUNG and "lehrkraft" or hemd(name)) .. ".png"})
	bw_schild(spieler)
	spieler:set_sky({type = "regular", clouds = true, sky_color = {day_sky = "#6FC3F7", day_horizon = "#CFEBFB", dawn_sky = "#F9B9A0", dawn_horizon = "#FFE2B0", night_sky = "#22406B", night_horizon = "#3C5F8F", fog_sun_tint = "#FFD98A", fog_moon_tint = "#A9C4E6", fog_tint_type = "custom"}})
	spieler:set_sun({texture = "blattwerk_sonne.png", scale = 1.6, sunrise_visible = false})
	spieler:set_clouds({color = "#FFFFFFE8", ambient = "#DCEBF7", density = 0.3, height = 110, thickness = 8})
end)

local klang = default.node_sound_wood_defaults()
local function block(name, titel, vorn, seite)
	core.register_node("blattwerk:" .. name, {description = titel, tiles = {seite, seite, seite, seite, seite, vorn}, paramtype2 = "facedir",
		is_ground_content = false, groups = {choppy = 2, oddly_breakable_by_hand = 2}, sounds = klang})
end
block("blatt", "Blatt", "blattwerk_blatt.png", "blattwerk_blatt_seite.png")
block("tablet", "Tablet", "blattwerk_tablet.png", "blattwerk_tablet_seite.png")
creative.formspec_add = creative.formspec_add .. "listcolors[#FFFFFF24;#FFC83D70;#FFFFFF38;#17324D;#FFFFFF]"

-- Die technische Zeile beim Betreten (Fassung, Verzögerung, Namen) sagt Kindern nichts.
local status = core.get_server_status
function core.get_server_status(name, betreten) if betreten then return nil end; return status(name, betreten) end
