-- Themenwelten. Welche gebaut wird, steht in der Einstellung blattwerk_modus (src/luanti/modi.ts, gleiche id). Gebaut wird genau einmal je Welt.
-- x nach rechts, z nach vorn, vom Startplatz aus gesehen. Boden: y = B, darüber wird gebaut.
local B = 8
local W = {}
bw_welten = W
W.modus = core.settings:get("blattwerk_modus") or ""
local lager = core.get_mod_storage()
local FARBEN = {"red", "blue", "yellow", "green", "orange", "violet", "cyan", "pink"}
W.plaetze = {}
for x, z, r in (core.settings:get("blattwerk_plaetze") or ""):gmatch("(%-?%d+),(%-?%d+),(%d+)") do table.insert(W.plaetze, {x = tonumber(x), z = tonumber(z), r = tonumber(r)}) end

-- ---- Bauzeug. Erst wird gesammelt, dann alles auf einmal gesetzt.
local plan
local function s(x, h, z, n, p) plan[(z + 200) * 400000 + (x + 200) * 1000 + h + 100] = {x, h, z, n, p or 0} end
local function q(x, h, z, b, hoch, t, n, hohl) -- Quader ab Ecke
	for i = 0, b - 1 do for j = 0, t - 1 do for k = 0, hoch - 1 do
		if not hohl or i == 0 or i == b - 1 or j == 0 or j == t - 1 then s(x + i, h + k, z + j, n) end
	end end end
end
local function baum(x, z, h, stamm, laub)
	h = h or 5
	for dx = -2, 2 do for dz = -2, 2 do for dy = -2, 1 do
		if math.abs(dx) + math.abs(dz) + math.max(0, dy) * 2 < 4 and not (dy == -2 and math.abs(dx) + math.abs(dz) > 2) then s(x + dx, h + dy, z + dz, laub or "default:leaves") end
	end end end
	for k = 1, h - 1 do s(x, k, z, stamm or "default:tree") end
end
local function weg(x1, z1, x2, z2, n) for x = math.min(x1, x2), math.max(x1, x2) do for z = math.min(z1, z2), math.max(z1, z2) do s(x, 0, z, n or "default:gravel") end end end
local function schild(x, h, z, text) s(x, h, z, "default:sign_wall_wood", 5); plan[(z + 200) * 400000 + (x + 200) * 1000 + h + 100][6] = text end -- hängt an der Rückwand, lesbar von vorn
-- Haus mit Satteldach. First läuft in x-Richtung, die Tür zeigt nach vorn (-z) oder hinten.
local function haus(x, z, b, t, h, wand, dach, ecke, hinten)
	q(x, 0, z, b, 1, t, "default:wood"); q(x, 1, z, b, h, t, wand, true)
	for _, e in ipairs({{0, 0}, {b - 1, 0}, {0, t - 1}, {b - 1, t - 1}}) do q(x + e[1], 1, z + e[2], 1, h, 1, ecke or "default:tree") end
	for i = 2, b - 3, 2 do for k = 2, h, 3 do s(x + i, k, z, "default:glass"); s(x + i, k, z + t - 1, "default:glass") end end
	for j = 2, t - 3, 2 do for k = 2, h, 3 do s(x, k, z + j, "default:glass"); s(x + b - 1, k, z + j, "default:glass") end end
	local n = math.ceil(t / 2)
	for i = 0, n do
		for k = -1, b do
			if i < n or t % 2 == 1 then s(x + k, h + 1 + i, z - 1 + i, "stairs:stair_" .. dach, 0); s(x + k, h + 1 + i, z + t - i, "stairs:stair_" .. dach, 2) end
		end
		if i > 0 then for j = i, t - 1 - i do s(x, h + i, z + j, wand); s(x + b - 1, h + i, z + j, wand) end end
	end
	if t % 2 == 1 then for k = -1, b do s(x + k, h + 1 + n, z + (t - 1) / 2, "stairs:slab_" .. dach) end end
	local tx, tz = x + math.floor(b / 2), hinten and z + t - 1 or z
	s(tx, 1, tz, "doors:door_wood_a", hinten and 2 or 0); s(tx, 2, tz, "doors:hidden", 0); s(tx, 1, z + math.floor(t / 2), "default:meselamp"); s(tx, 1, z + math.floor(t / 2), "air"); s(tx, h, z + math.floor(t / 2), "default:meselamp")
end
local function turm(x, z, b, h, wand, dach) q(x, 1, z, b, h, b, wand, true); for i = 0, b - 1, 2 do s(x + i, h + 1, z, wand); s(x + i, h + 1, z + b - 1, wand); s(x, h + 1, z + i, wand); s(x + b - 1, h + 1, z + i, wand) end; q(x, h, z, b, 1, b, "default:wood"); if dach then for i = 0, math.floor(b / 2) do q(x + i, h + 1 + i, z + i, b - 2 * i, 1, b - 2 * i, dach) end end end
local BILD = {D = "wool:black", W = "wool:white", H = "wool:cyan", P = "wool:pink", R = "wool:red", G = "wool:yellow", B = "wool:blue"}
local BLATT = {"DDDDDDDD   ", "DWWWWWWDD  ", "DWWWWWWDHD ", "DWWWWWWDDDD", "DWWWWWWWWWD", "DWWDWWWDWWD", "DWWDWWWDWWD", "DPWWWWWWWPD", "DWWRRRRRWWD", "DWWWRRRWWWD", "DWWWWWWWWWD", "DWBBBBBBBWD", "DDDDDDDDDDD", "  DD   DD  "}
local TABLET = {" BBBBBBBBB ", "BDDDDDDDDDB", "BDDDDDDDDDB", "BDDGDDDGDDB", "BDDGDDDGDDB", "BDDDDDDDDDB", "BDGDDDDDGDB", "BDDGGGGGDDB", "BDDDDDDDDDB", "BBBBBWBBBBB", " BBBBBBBBB ", "  DD   DD  "}
local function gemalt(x, h, z, zeilen, tief)
	for r, t in ipairs(zeilen) do for i = 1, #t do local f = BILD[t:sub(i, i)]; if f then for k = 0, tief - 1 do s(x + i - 1, h + #zeilen - r, z + k, k == 0 and f or (f == "wool:black" and "wool:black" or #zeilen > 12 and "wool:white" or "wool:blue")) end end end end
end
local function platz(p, i)
	local f = "wool:" .. FARBEN[(i - 1) % 8 + 1]
	for k = -p.r - 1, p.r + 1 do for _, e in ipairs({{k, -p.r - 1}, {k, p.r + 1}, {-p.r - 1, k}, {p.r + 1, k}}) do s(p.x + e[1], 0, p.z + e[2], f) end end
	for _, a in ipairs({-1, 1}) do for _, b in ipairs({-1, 1}) do q(p.x + a * (p.r + 1), 1, p.z + b * (p.r + 1), 1, 2, 1, f); s(p.x + a * (p.r + 1), 3, p.z + b * (p.r + 1), "default:meselamp") end end
end
local BLUMEN = {"flowers:rose", "flowers:tulip", "flowers:dandelion_yellow", "flowers:geranium", "flowers:viola", "flowers:dandelion_white"}

-- ---- Die Themen
local T = {}
function T.schatzkarte(z)
	for x = -78, 78 do for y = -58, 98 do
		local a, w = math.sqrt(x * x + (y - 20) ^ 2), math.atan2(y - 20, x)
		local rand = 52 + 5 * math.sin(3 * w) + 4 * math.sin(5 * w + 1)
		if a > rand then s(x, 0, y, "default:water_source"); s(x, -1, y, "default:water_source"); s(x, -2, y, "default:sand") elseif a > rand - 7 then s(x, 0, y, "default:sand") end
	end end
	for _, h in ipairs({{-26, 30, 13, 7}, {24, 44, 10, 6}, {30, 4, 8, 4}}) do for x = -h[3], h[3] do for y = -h[3], h[3] do
		local k = math.floor((1 - (x * x + y * y) / (h[3] * h[3])) * h[4] + .5); if k > 0 then for i = 1, k - 1 do s(h[1] + x, i, h[2] + y, "default:stone") end; s(h[1] + x, k, h[2] + y, "default:dirt_with_grass") end
	end end end
	turm(-28, 28, 5, 14, "default:stonebrick", "wool:red") -- Leuchtturm auf dem Hügel
	for i, f in ipairs({"red", "blue", "yellow"}) do local x, y = ({2, -12, 14})[i], ({26, 52, 60})[i]; q(x, 1, y, 3, 3, 3, "wool:" .. f); s(x + 1, 4, y + 1, "wool:" .. f) end
	for i = -7, 7 do local b = 2 - math.floor(math.abs(i) / 4); for k = -b, b do s(34 + k, 1, 30 + i, "default:wood") end; s(34 - b, 2, 30 + i, "default:wood"); s(34 + b, 2, 30 + i, "default:wood") end; q(34, 2, 30, 1, 8, 1, "default:tree"); q(31, 5, 31, 7, 4, 1, "wool:white") -- gestrandetes Schiff
	for _, b in ipairs({{-10, 8}, {12, 14}, {-6, 38}, {8, 48}, {-38, 14}, {20, 24}, {-16, 62}, {-34, 48}}) do baum(b[1], b[2], z:next(6, 8), "default:jungletree", "default:jungleleaves") end
	weg(0, -30, 0, 60, "default:sand"); weg(-24, 20, 30, 20, "default:sand")
end
function T.quaderwerkstatt() for i, f in ipairs({"blue", "yellow", "red"}) do q(-4, i, 64, 9, 1, 5, "wool:" .. f) end; q(1, 3, 64, 4, 1, 3, "air"); schild(0, 2, 63, "9 · 5 · 3 = ?") end
function T.schulhaus()
	for x = -40, 40 do for z = -12, 60 do if x % 10 == 0 or z % 10 == 0 then s(x, 0, z, "default:sandstone") end; if x % 10 == 0 and z % 10 == 0 then s(x, 0, z, "wool:yellow") end end end
	q(-18, 1, 42, 37, 8, 12, "wool:white", true); q(-18, 5, 42, 37, 1, 12, "wool:white"); q(-19, 9, 41, 39, 1, 14, "wool:red"); for x = -16, 16, 4 do if math.abs(x) > 2 then for _, h in ipairs({2, 6}) do q(x - 1, h, 42, 3, 2, 1, "default:glass"); q(x - 1, h, 53, 3, 2, 1, "default:glass") end end end
	q(-2, 1, 42, 5, 4, 1, "default:glass"); q(-1, 1, 42, 3, 3, 1, "air"); q(-6, 10, 44, 13, 3, 8, "default:brick", true); q(-7, 13, 43, 15, 1, 10, "wool:red"); gemalt(-1, 10, 43, {"GGG", "GWG", "GGG"}, 1); weg(-2, -8, 2, 41, "default:silver_sandstone_block")
	for _, x in ipairs({-28, 28}) do for z = 0, 40, 10 do baum(x + (z % 20 == 0 and 2 or -2), z + 4, 6) end end
end
function T.baubote() for _, p in ipairs(W.plaetze) do q(p.x - (p.x > 0 and 7 or -7), 1, p.z - 5, 1, 4, 11, "default:brick") end
	for i, m in ipairs({{0, 1, 0, "red"}, {1, 1, 0, "yellow"}, {2, 1, 0, "red"}, {0, 1, 1, "blue"}, {0, 2, 0, "yellow"}, {0, 3, 0, "green"}, {2, 2, 0, "blue"}, {1, 2, 0, "green"}}) do s(-1 + m[1], m[2], 54 + m[3], "wool:" .. m[4]) end end
function T.regelwelt() -- Bäche trennen die Nachbarn: Eine Brücke geht nur gemeinsam. Hinten ein beschädigtes Haus als Gesprächsanlass
	for _, x in ipairs({-18, 18}) do for _, z in ipairs({7, 24, 41}) do q(x - 8, 0, z, 17, 1, 4, "default:river_water_source"); q(x - 8, 1, z, 17, 1, 4, "air") end end
	haus(-4, 68, 9, 7, 3, "default:wood", "brick", "default:tree"); q(-5, 2, 67, 4, 6, 3, "air"); q(2, 4, 67, 4, 4, 4, "air"); s(-3, 1, 68, "air")
	for _, k in ipairs({{-6, 65}, {-3, 64}, {-7, 68}, {5, 65}, {7, 67}}) do s(k[1], 1, k[2], k[1] % 2 == 0 and "default:wood" or "default:brick") end
	q(-13, 1, 66, 5, 3, 1, "default:stonebrick"); schild(-11, 2, 65, "Was ist hier passiert?"); q(9, 1, 66, 5, 3, 1, "default:stonebrick"); schild(11, 2, 65, "Wer hilft beim Aufbauen?")
	q(4, 1, 60, 7, 4, 1, "default:stone_block"); q(3, 1, 60, 1, 5, 1, "default:tree"); q(11, 1, 60, 1, 5, 1, "default:tree"); schild(7, 4, 59, "Regelwand: Hier hängt ihr eure Regeln auf.")
end
function T.kulisse() -- Von vorn ein Schloss, von hinten eine Wand mit Stützen
	local z, w = 72, "default:silver_sandstone_block"
	q(-12, 1, z, 25, 8, 1, w); for x = -12, 12, 2 do s(x, 9, z, w) end
	for _, x in ipairs({-16, 12}) do q(x, 1, z, 5, 13, 1, "default:stonebrick"); for i = 0, 4, 2 do s(x + i, 14, z, "default:stonebrick") end; for _, h in ipairs({4, 8, 11}) do s(x + 2, h, z, "default:glass") end end
	q(-4, 1, z, 9, 15, 1, "default:stonebrick"); for i = 0, 4 do q(-4 + i, 16 + i, z, 9 - 2 * i, 1, 1, "wool:red") end; q(-1, 1, z, 3, 4, 1, "default:tree"); s(0, 12, z, "default:goldblock"); for _, x in ipairs({-2, 2}) do q(x, 8, z, 1, 2, 1, "default:glass") end
	for _, x in ipairs({-9, -6, 6, 9}) do q(x, 4, z, 1, 2, 1, "default:glass") end
	for _, x in ipairs({-14, -7, 7, 14}) do for i = 1, 5 do s(x, 7 - i, z + i, "default:wood") end; s(x, 1, z + 6, "default:tree") end
	for i, k in ipairs({{0, 61, "Kamera 1: Was siehst du?"}, {-24, 74, "Kamera 2: Was hat sich geändert?"}, {0, 84, "Kamera 3: Und jetzt?"}}) do s(k[1], 0, k[2], "wool:yellow"); q(k[1] + 2, 1, k[2] + 1, 1, 2, 1, "default:tree"); schild(k[1] + 2, 2, k[2], k[3]) end
	for _, p in ipairs(W.plaetze) do s(p.x + (p.x > 0 and -5 or 5), 0, p.z, "wool:yellow") end
end
function T.ausstellung() -- Je Platz eine Rückwand für Tafeln, hinten ein Beispiel
	for _, p in ipairs(W.plaetze) do q(p.x - 4, 1, p.z + 5, 9, 3, 1, "default:silver_sandstone_block"); q(p.x - 4, 4, p.z + 5, 9, 1, 1, "wool:white") end
	for x = -13, 13 do for z = 62, 84 do s(x, 0, z, (x + z) % 2 == 0 and "default:silver_sandstone_block" or "default:stone_block"); s(x, 1, z, "air") end end
	for h = 1, 15 do q(-2, h, 72, 5, 1, 5, math.floor((h - 1) / 3) % 2 == 0 and "wool:white" or "wool:red", true) end; q(-3, 16, 71, 7, 1, 7, "default:stonebrick"); q(-1, 17, 73, 3, 3, 3, "default:glass", true); q(0, 17, 74, 1, 2, 1, "default:meselamp"); q(-2, 20, 72, 5, 1, 5, "wool:red"); q(-1, 21, 73, 3, 1, 3, "wool:red")
	q(-10, 1, 68, 5, 3, 1, "wool:white"); q(6, 1, 68, 5, 3, 1, "wool:white"); q(6, 1, 80, 5, 3, 1, "wool:white")
	schild(-8, 2, 67, "Leuchtturm. Sein Licht zeigt Schiffen nachts den Weg."); schild(8, 2, 67, "Jeder Turm blinkt in einem eigenen Takt. So erkennt man ihn."); schild(8, 2, 79, "Und woher wissen wir das? Hier steht eure Quelle.")
end
function T.nochrunde() -- Jahrmarkt mit sechs Tricks, mit denen Spiele uns festhalten
	for x = -20, 20 do for z = 60, 92 do s(x, 0, z, (x + z) % 2 == 0 and "default:sandstone_block" or "default:silver_sandstone_block"); s(x, 1, z, "air") end end
	local x0, z0 = -17, 76; q(x0 + 1, 1, z0 + 1, 5, 25, 5, "wool:violet") -- Turm mit Treppe rundherum
	local ring = {}; for i = 0, 6 do table.insert(ring, {i, 0}) end; for i = 1, 6 do table.insert(ring, {6, i}) end; for i = 5, 0, -1 do table.insert(ring, {i, 6}) end; for i = 5, 1, -1 do table.insert(ring, {0, i}) end
	for k = 0, 47 do local r = ring[k % 24 + 1]; s(x0 + r[1], 1 + math.floor(k / 2), z0 + r[2], k % 4 < 2 and "wool:yellow" or "wool:orange") end
	schild(x0 + 3, 4, z0, "Nur noch 3 Stufen!"); schild(x0 + 3, 16, z0, "Fast oben! Nur noch 3 Stufen!"); q(x0 + 3, 26, z0 + 3, 1, 2, 1, "default:goldblock"); schild(x0 + 3, 26, z0 + 2, "Bald kommt Stufe 2. Bleib dran!")
	local function bude(x, z, f, text) q(x, 1, z, 7, 4, 1, "wool:" .. f); for i = 0, 6 do q(x + i, 5, z - 2, 1, 1, 3, i % 2 == 0 and "wool:white" or "wool:" .. f) end; q(x, 1, z - 2, 1, 4, 1, "default:tree"); q(x + 6, 1, z - 2, 1, 4, 1, "default:tree"); schild(x + 3, 3, z - 1, text) end
	bude(-16, 68, "red", "Was ist drin? Öffne noch eine!"); for i = 1, 5, 2 do s(-16 + i, 1, 67, "default:chest", 2) end
	bude(-4, 74, "blue", "Tag 6 von 7. Morgen nicht vergessen!"); for i = 0, 6 do s(-4 + i, 4, 74, i < 6 and "wool:green" or "default:goldblock") end
	bude(10, 68, "green", "Du bist auf Platz 4. Nur 2 Punkte fehlen!"); q(11, 6, 68, 1, 2, 1, "default:stone_block"); q(13, 6, 68, 1, 3, 1, "default:goldblock"); q(15, 6, 68, 1, 1, 1, "default:brick")
	bude(10, 82, "pink", "Nur noch heute!"); for i = 1, 5, 2 do s(10 + i, 1, 81, "default:goldblock") end
	q(-4, 1, 91, 9, 6, 1, "wool:dark_grey"); q(-1, 1, 91, 3, 3, 1, "air"); schild(0, 5, 90, "Ausgang. Willst du wirklich schon gehen?")
end
function T.laufstrecke()
	for i = 0, 5 do local x = -21 + i * 8; weg(x, -10, x + 3, 90, i % 2 == 0 and "default:silver_sandstone_block" or "default:sandstone_block"); for z = -10, 90, 10 do local n = (z + 10) / 10; q(x, 0, z, 4, 1, 1, "wool:" .. (n % 5 == 0 and "red" or "yellow")); s(x + 4, 1, z, "wool:" .. FARBEN[i + 1]); s(x + 4, 2, z, "default:torch", 1) end end
	for _, z in ipairs({-10, 90}) do q(-23, 1, z, 1, 7, 1, "default:tree"); q(24, 1, z, 1, 7, 1, "default:tree"); for x = -23, 24 do for h = 6, 7 do s(x, h, z, (x + h) % 2 == 0 and "wool:black" or "wool:white") end end end
	for k = 0, 3 do q(-32, 1 + k, 10 + 0 * k, 6 - k, 1, 60, "default:brick") end
end
function T.bitmauer()
	local function byte(x, h, z, n) for i = 0, 7 do local an = math.floor(n / 2 ^ (7 - i)) % 2 == 1; q(x + i * 2, h, z, 2, 2, 1, an and "wool:white" or "wool:black") end end
	for i, c in ipairs({"B", "L", "A", "T", "T"}) do byte(-8, 1 + (5 - i) * 2 + 1, 66, c:byte()) end; q(-9, 1, 66, 18, 1, 1, "default:meselamp"); q(-9, 12, 66, 18, 1, 1, "wool:blue"); q(-9, 1, 66, 1, 12, 1, "wool:blue"); q(8, 1, 66, 1, 12, 1, "wool:blue")
	for _, p in ipairs(W.plaetze) do for i = 0, 7 do s(p.x - 4 + i, 0, p.z, i % 2 == 0 and "default:stone_block" or "default:silver_sandstone_block"); schild(p.x - 4 + i, 1, p.z - 1, tostring(2 ^ (7 - i))) end end
end
function T.bauroboter() -- Drei Vorbilder hinten: Reihe, Mauer mit Fenstern, Turm
	q(-14, 1, 66, 10, 1, 1, "wool:red"); q(-1, 1, 66, 7, 5, 1, "wool:yellow"); for i = 1, 5, 2 do s(-1 + i, 3, 66, "default:glass") end
	for h = 1, 8 do q(10, h, 66, 5, 1, 5, h % 2 == 1 and "wool:blue" or "wool:white", true) end; for h = 3, 7, 2 do s(12, h, 66, "default:glass") end
	schild(-10, 2, 65, "10 Blöcke"); schild(2, 7, 65, "7 breit, 5 hoch")
end
function T.wald(z)
	local l = {}
	for x = -40, 40, 7 do for y = 2, 70, 7 do local a, b = x + z:next(-2, 2), y + z:next(-2, 2); if math.abs(a) > 4 and z:next(1, 10) > 2 then baum(a, b, z:next(5, 7)); table.insert(l, a .. "," .. b) end end end
	lager:set_string("baeume", table.concat(l, ";"))
	weg(-1, -20, 1, 76, "default:dirt"); for x = -16, 16 do if math.abs(x) > 1 then s(x, 1, 44, "default:fence_wood"); s(x, 1, 74, "default:fence_wood") end end; for y = 44, 74 do s(-16, 1, y, "default:fence_wood"); s(16, 1, y, "default:fence_wood") end
	for i, p in ipairs({{-22, -8}, {22, -8}, {-34, -4}, {34, -4}}) do q(p[1] - 2, 0, p[2] - 2, 5, 1, 5, "wool:" .. FARBEN[i]); s(p[1], 1, p[2], "default:chest") end
	for i = 1, 60 do s(z:next(-40, 40), 1, z:next(-10, -4), BLUMEN[z:next(1, 6)]) end
end
local function tempel(x, z, b, t, h)
	for i = 0, 2 do q(x - 3 + i, 1 + i, z - 3 + i, b + 6 - 2 * i, 1, t + 6 - 2 * i, "default:silver_sandstone_block") end
	for i = 0, b - 1, 3 do for _, y in ipairs({z, z + t - 1}) do q(x + i, 4, y, 1, h, 1, "default:silver_sandstone"); end end; for j = 0, t - 1, 3 do for _, a in ipairs({x, x + b - 1}) do q(a, 4, z + j, 1, h, 1, "default:silver_sandstone") end end
	q(x - 1, 4 + h, z - 1, b + 2, 1, t + 2, "default:silver_sandstone_block"); q(x + 4, 4, z + 4, b - 8, h, t - 8, "default:sandstonebrick", true); q(x + math.floor(b / 2) - 1, 4, z + 4, 3, 3, 1, "air")
	for i = 0, math.floor(b / 2) + 1 do local n = b + 2 - 2 * i; if n > 0 then q(x - 1 + i, 5 + h + math.floor(i / 2), z - 1, n, 1, t + 2, i % 2 == 0 and "default:desert_stonebrick" or "default:desert_stonebrick") end end
	for i = 2, b - 3, 3 do s(x + i, 5 + h, z - 1, "wool:blue") end
end
function T.agora() for x = -13, 13 do for z = -12, 46 do s(x, 0, z, (x + z) % 2 == 0 and "default:sandstone_block" or "default:silver_sandstone_block") end end; tempel(-9, 58, 19, 25, 7)
	for i = 0, 3 do for x = -8 - i, 8 + i do for _, e in ipairs({0}) do s(x, 1 + i, 34 + i * 2 + e, "stairs:stair_sandstone", 0); s(x, 1 + i, 35 + i * 2, "default:sandstone_block") end end; for k = 1, i do q(-8 - i, k, 34 + i * 2, 17 + 2 * i, 1, 2, "default:sandstone_block") end end
	q(-1, 1, 20, 3, 2, 3, "default:sandstone_block"); q(0, 3, 21, 1, 3, 1, "default:goldblock") for _, z in ipairs({0, 12, 24}) do baum(-15, z, 5, nil, "default:aspen_leaves"); baum(15, z, 5, nil, "default:aspen_leaves") end end
function T.limes()
	for x = -76, 76 do for h = 1, 4 do s(x, h, 20, "default:tree") end; if x % 2 == 0 then s(x, 5, 20, "default:tree") end; q(x, 0, 16, 1, 1, 2, "default:water_source") end
	q(-3, 1, 20, 7, 6, 1, "default:stonebrick"); q(-1, 1, 20, 3, 4, 1, "air"); q(-1, 0, 14, 3, 1, 6, "default:wood"); weg(-1, -20, 1, 13, "default:dirt"); weg(-1, 21, 1, 74, "default:stone_block"); weg(-40, 37, 40, 39, "default:stone_block"); weg(-2, 21, -2, 74, "default:cobble"); weg(2, 21, 2, 74, "default:cobble")
	for _, x in ipairs({-46, 46, -12, 10}) do turm(x, 21, 5, 10, "wool:white", "default:brick"); q(x + 1, 5, 20, 3, 1, 1, "default:wood"); s(x + 2, 6, 21, "default:glass") end
	for _, h in ipairs({{-44, -8}, {-10, 2}, {38, -10}, {6, -14}}) do haus(h[1], h[2], 7, 5, 2, "default:wood", "wood", "default:tree") end
	q(-10, 1, 60, 21, 1, 14, "default:silver_sandstone_block"); for x = -9, 9, 3 do q(x, 2, 60, 1, 6, 1, "default:silver_sandstone"); q(x, 2, 72, 1, 6, 1, "default:silver_sandstone") end; q(-10, 8, 60, 21, 1, 14, "default:brick"); q(-7, 2, 64, 15, 6, 7, "wool:white", true); q(-1, 2, 64, 3, 3, 1, "air") -- Therme am Forum
end
function T.stadtluft()
	for x = -38, 38 do for z = -14, 62 do if (x * x) / 1444 + (z - 24) ^ 2 / 1444 < 1.25 then s(x, 0, z, (x + 2 * z) % 5 < 2 and "default:cobble" or "default:gravel") end end end
	for h = 1, 6 do for x = -36, 36 do s(x, h, -12, "default:stonebrick"); s(x, h, 60, "default:stonebrick") end; for z = -12, 60 do s(-36, h, z, "default:stonebrick"); s(36, h, z, "default:stonebrick") end end
	for k = -36, 36, 2 do s(k, 7, -12, "default:stonebrick"); s(k, 7, 60, "default:stonebrick"); s(-36, 7, 24 + k, "default:stonebrick"); s(36, 7, 24 + k, "default:stonebrick") end
	for _, e in ipairs({{-38, -14}, {34, -14}, {-38, 58}, {34, 58}}) do turm(e[1], e[2], 5, 10, "default:stonebrick", "wool:red") end; turm(-7, -14, 5, 10, "default:stonebrick", "wool:blue"); turm(3, -14, 5, 10, "default:stonebrick", "wool:blue"); q(-2, 1, -12, 5, 5, 1, "air")
	haus(-8, 44, 17, 9, 7, "wool:white", "brick", "default:tree"); q(-3, 0, 14, 7, 1, 7, "default:stone_block"); q(-1, 1, 16, 3, 1, 3, "default:cobble", true); s(0, 1, 17, "default:river_water_source"); for _, x in ipairs({-9, 6}) do for z = 4, 28, 8 do q(x, 1, z, 4, 1, 2, "default:wood"); q(x, 4, z - 1, 4, 1, 4, "wool:" .. FARBEN[(z / 4) % 8 + 1]); for _, e in ipairs({{0, -1}, {3, -1}, {0, 2}, {3, 2}}) do q(x + e[1], 1, z + e[2], 1, 3, 1, "default:fence_wood") end end end
	turm(-30, 46, 7, 18, "default:stonebrick", "default:copperblock"); haus(-23, 47, 12, 7, 6, "default:stonebrick", "brick", "default:stone_block"); haus(16, 47, 9, 7, 5, "default:brick", "wood"); haus(27, 47, 7, 7, 4, "wool:white", "wood")
end
function T.onevillage() weg(-2, -14, 2, 60, "default:silver_sandstone_block"); weg(-40, 14, 40, 18, "default:silver_sandstone_block"); for x = -6, 6 do for z = 10, 22 do if x * x + (z - 16) ^ 2 < 40 then s(x, 0, z, "default:stone_block") end end end
	q(-2, 1, 14, 5, 1, 5, "default:stone_block", true); q(-1, 1, 15, 3, 1, 3, "default:river_water_source"); q(0, 1, 16, 1, 3, 1, "default:stonebrick"); s(0, 4, 16, "default:meselamp"); haus(-40, 48, 9, 7, 4, "wool:yellow", "wood"); haus(32, 48, 9, 7, 4, "wool:pink", "brick"); haus(-6, 62, 13, 7, 5, "wool:white", "brick") end
function T.mauerskelett()
	q(-13, 0, 78, 11, 1, 9, "default:stone_block"); q(-13, 1, 78, 11, 5, 9, "default:stonebrick", true); q(-13, 6, 78, 11, 1, 9, "wool:dark_grey"); q(-9, 1, 78, 2, 3, 1, "air"); s(-5, 3, 78, "default:glass"); s(-12, 3, 78, "default:glass")
	q(3, 0, 78, 11, 1, 9, "default:wood"); q(3, 1, 78, 11, 4, 9, "default:glass", true); for x = 3, 13, 5 do for _, z in ipairs({78, 82, 86}) do q(x, 1, z, 1, 5, 1, "default:tree") end end; q(2, 6, 77, 13, 1, 11, "wool:white"); q(5, 1, 78, 2, 3, 1, "air"); s(8, 5, 82, "default:meselamp"); s(-8, 5, 82, "default:meselamp")
end
function T.quartier(z)
	weg(-48, 6, 48, 8, "default:stone_block"); for x = -41, 41 do for _, y in ipairs({11, 93}) do if math.abs(x) > 2 then s(x, 1, y, "default:fence_wood") end end end; for y = 11, 93 do s(-41, 1, y, "default:fence_wood"); s(41, 1, y, "default:fence_wood") end
	for x = -40, 40, 10 do for y = 12, 92, 10 do s(x, 0, y, "wool:yellow") end end
	for i, h in ipairs({{-62, 14}, {-62, 30}, {-62, 46}, {-62, 62}, {48, 14}, {48, 30}, {48, 46}, {48, 62}}) do haus(h[1], h[2], 11, 8, 4 + i % 3 * 2, ({"wool:white", "wool:yellow", "default:brick", "wool:pink"})[i % 4 + 1], i % 2 == 0 and "brick" or "wood") end; weg(-49, 9, -45, 80, "default:stone_block"); weg(44, 9, 47, 80, "default:stone_block")
	haus(-8, -21, 5, 5, 3, "wool:white", "wood"); schild(0, 1, 10, "Hier plant ihr: 81 × 81 Meter")
end
function T.staat()
	weg(-7, -14, 7, 55, "default:silver_sandstone_block"); for _, z in ipairs({4, 16, 28, 40}) do weg(-46, z - 1, 46, z, "default:gravel") end; for _, x in ipairs({-32, -20, 20, 32}) do weg(x, -8, x, 52, "default:gravel") end
	for i, p in ipairs(W.plaetze) do s(p.x, 1, p.z - p.r - 1, "wool:white"); schild(p.x, 1, p.z - p.r - 2, "Grundstück " .. i) end
	-- Rathaus: Säulen vorn, ein Saal mit Bänken, an der Rückwand die Schalter
	q(-10, 0, 58, 21, 1, 19, "default:stone_block"); q(-10, 1, 62, 21, 7, 15, "wool:white", true); for x = -10, 10, 4 do q(x, 1, 59, 1, 7, 1, "default:sandstonebrick"); q(x, 1, 62, 1, 7, 1, "default:sandstonebrick") end
	for i = 0, 5 do q(-11 + 2 * i, 8 + i, 58, 23 - 4 * i, 1, 20, "default:brick") end; q(-1, 14, 66, 3, 3, 3, "wool:white"); s(0, 15, 65, "default:goldblock"); q(-2, 1, 62, 5, 4, 1, "air")
	for x = -8, 8, 4 do if x ~= 0 then q(x, 3, 62, 1, 3, 1, "default:glass"); q(x, 3, 76, 1, 3, 1, "default:glass") end end; for z = 65, 73, 4 do q(-10, 3, z, 1, 3, 1, "default:glass"); q(10, 3, z, 1, 3, 1, "default:glass"); s(-5, 7, z, "default:meselamp"); s(5, 7, z, "default:meselamp") end
	q(-1, 0, 62, 3, 1, 14, "wool:red"); for z = 65, 71, 2 do for _, x in ipairs({-7, 3}) do for i = 0, 4 do s(x + i, 1, z, "stairs:stair_wood", 0) end end end
	for x = -4, 4, 2 do s(x, 1, 75, "default:sandstonebrick"); s(x, 2, 75, "blattwerk:rathaus"); s(x, 3, 75, "default:sandstonebrick") end; schild(0, 5, 75, "Rathaus: Klickt mit rechts auf einen goldenen Schalter.")
	for i, z in ipairs({6, 18, 30}) do for _, x in ipairs({-6, 3}) do q(x, 1, z, 4, 1, 2, "default:wood"); q(x, 4, z - 1, 4, 1, 4, "wool:" .. FARBEN[i]); for _, e in ipairs({{0, -1}, {3, -1}, {0, 2}, {3, 2}}) do q(x + e[1], 1, z + e[2], 1, 3, 1, "default:fence_wood") end end end
	q(-2, 1, 42, 5, 1, 5, "default:stone_block", true); q(-1, 1, 43, 3, 1, 3, "default:river_water_source"); q(0, 1, 44, 1, 3, 1, "default:stonebrick"); s(0, 4, 44, "default:goldblock")
end
function T.dorfzukunft(z)
	weg(-60, 14, 60, 16, "default:stone_block"); weg(-1, -20, 1, 70, "default:gravel"); turm(-24, 24, 5, 16, "wool:white", "wool:red"); haus(-19, 24, 13, 7, 6, "wool:white", "brick", "default:stone_block")
	for i, h in ipairs({{-42, 2}, {-28, 2}, {-14, 4}, {8, 2}, {22, 4}, {38, 2}, {8, 22}, {26, 24}, {-44, 24}, {8, 40}, {-20, 42}}) do local leer = i % 3 == 0; haus(h[1], h[2], 9, 7, 3 + i % 2, leer and "default:cobble" or ({"wool:white", "wool:yellow", "default:brick"})[i % 3 + 1], leer and "wood" or "brick") end
	for x = 24, 54 do for y = 40, 68 do s(x, 0, y, y % 3 == 0 and "default:river_water_source" or "farming:soil_wet"); if y % 3 ~= 0 then s(x, 1, y, x < 39 and "farming:wheat_8" or "farming:cotton_8") end end end
	for _, p in ipairs({{-50, 56}, {-34, 66}}) do q(p[1], 1, p[2], 2, 18, 2, "wool:white"); for k = 1, 8 do s(p[1], 18 + k, p[2] - 1, "wool:white"); s(p[1] - k, 18 - math.floor(k / 2), p[2] - 1, "wool:white"); s(p[1] + k, 18 - math.floor(k / 2), p[2] - 1, "wool:white") end; s(p[1], 18, p[2] - 1, "wool:red") end
end
function T.schichten() for i, f in ipairs({"blue", "green", "yellow", "orange", "red", "violet", "white"}) do q(-7 + i, i, 74 + i, 15 - 2 * i, 1, 15 - 2 * i, "wool:" .. f) end end

-- ---- Bauen
local OHNE = {schatzkarte = true, limes = true, stadtluft = true, quartier = true, dorfzukunft = true, laufstrecke = true}
if T[W.modus] then
	-- Rundherum eine ruhige Wiese statt Schnee oder Wüste
	core.register_on_mods_loaded(function()
		core.clear_registered_decorations(); core.clear_registered_biomes()
		core.register_biome({name = "wiese", node_top = "default:dirt_with_grass", depth_top = 1, node_filler = "default:dirt", depth_filler = 3, y_min = -31000, y_max = 31000, heat_point = 50, humidity_point = 50})
	end)
	W.start = {x = 0, y = B + 1, z = W.modus == "schatzkarte" and -24 or -38}
	function W.baue()
		if lager:get_string("gebaut") == W.modus then return end
		core.emerge_area({x = -80, y = 0, z = -60}, {x = 80, y = 47, z = 100}, function(_, _, rest)
			if rest > 0 or lager:get_string("gebaut") == W.modus then return end
			plan = {}; local z = PseudoRandom(#W.modus * 97 + W.modus:byte(1))
			local tor = W.modus == "schatzkarte" and -14 or -26
			if W.modus ~= "schatzkarte" then
				for _ = 1, 90 do local x, y = z:next(-78, 78), z:next(-56, 98); if (math.abs(x) > 44 or y < -30) and math.abs(x) > 14 then baum(x, y, z:next(5, 7), nil, z:next(1, 3) == 1 and "default:aspen_leaves" or nil) end end
				for _ = 1, 260 do local x, y = z:next(-70, 70), z:next(-50, 90); if math.abs(x) > 3 then s(x, 1, y, z:next(1, 3) == 1 and BLUMEN[z:next(1, 6)] or "default:grass_" .. z:next(1, 4)) end end
				weg(-1, -44, 1, OHNE[W.modus] and -14 or 70, "default:silver_sandstone_block")
			end
			for i, p in ipairs(W.plaetze) do for x = -p.r, p.r do for y = -p.r, p.r do for h = 1, 9 do s(p.x + x, h, p.z + y, "air") end; s(p.x + x, 0, p.z + y, "default:dirt_with_grass") end end; platz(p, i) end
			T[W.modus](z)
			if W.modus == "schatzkarte" then for x = -16, 16 do for y = tor - 1, tor + 3 do s(x, 0, y, "default:sand") end end end
			gemalt(-15, 1, tor, BLATT, 2); gemalt(5, 1, tor, TABLET, 2)
			local je, param = {}, {}
			for _, n in pairs(plan) do local k = n[4]; local p = {x = n[1], y = B + n[2], z = n[3]}; if n[5] == 0 and not n[6] then je[k] = je[k] or {}; table.insert(je[k], p) else table.insert(param, {p, k, n[5], n[6]}) end end
			local namen = {}; for k in pairs(je) do if not core.registered_nodes[k] then core.log("error", "[blattwerk] unbekannter Block " .. k) else table.insert(namen, k) end end
			table.sort(namen, function(a, b) local x, y = a:find("water") and 1 or 0, b:find("water") and 1 or 0; if x ~= y then return x < y end; return a < b end)
			for _, k in ipairs(namen) do core.bulk_set_node(je[k], {name = k, param2 = k:find("leaves") and 1 or 0}) end
			for _, e in ipairs(param) do
				if not core.registered_nodes[e[2]] then core.log("error", "[blattwerk] unbekannter Block " .. e[2]) else
				core.set_node(e[1], {name = e[2], param2 = e[4] and 4 or e[3]}); if e[4] then local m = core.get_meta(e[1]); m:set_string("text", e[4]); m:set_string("infotext", e[4]) end end
			end
			plan = nil; lager:set_string("gebaut", W.modus); core.log("action", "[blattwerk] gebaut " .. W.modus)
			for _, sp in ipairs(core.get_connected_players()) do sp:set_pos(W.start); sp:set_look_horizontal(0); sp:set_look_vertical(0.05) end
		end)
	end
	core.register_on_newplayer(function(sp) sp:set_look_horizontal(0); sp:set_look_vertical(0.05); core.after(0, function() if sp:is_player() then sp:set_pos(vector.offset(W.start, math.random(-3, 3), 0, math.random(-3, 2))) end end) end)
	core.after(0, W.baue)
end

-- ---- Wald: wie viele Bäume noch stehen. Gezählt wird unten am Stamm, Nachgepflanztes zählt, sobald es ein Baum ist.
if W.modus == "wald" then
	local stehen, liste = {}, nil
	local function lies() liste = {}; for x, z in lager:get_string("baeume"):gmatch("(%-?%d+),(%-?%d+)") do table.insert(liste, {x = tonumber(x), y = B + 1, z = tonumber(z)}) end end
	core.register_on_placenode(function(pos, neu) if neu.name == "default:sapling" and pos.y == B + 1 then lager:set_string("baeume", lager:get_string("baeume") .. ";" .. pos.x .. "," .. pos.z); lies() end end)
	local function zaehle()
		if not liste or #liste == 0 then lies() end
		local n, jung = 0, 0
		for i, p in ipairs(liste) do local k = core.get_node_or_nil(p); if k then stehen[i] = k.name == "default:tree" and 2 or k.name == "default:sapling" and 1 or 0 end; local w = stehen[i] or 2; if w == 2 then n = n + 1 elseif w == 1 then jung = jung + 1 end end
		W.zeile = #liste > 0 and ("Bäume: " .. n .. (jung > 0 and "   Setzlinge: " .. jung or "")) or nil
		core.after(3, zaehle)
	end
	core.after(3, zaehle)
end

-- Hier zählt nur, was man selbst sammelt: Der Rucksack ist am Anfang fast leer, ein Baum braucht Zeit, verletzt wird trotzdem niemand.
if W.modus == "wald" then
	local frei = core.is_creative_enabled
	function core.is_creative_enabled(n) if n and n ~= "" and n ~= "lehrkraft" then return false end; return frei(n) end
	core.register_on_newplayer(function(sp) local i = sp:get_inventory(); i:set_list("main", {}); i:set_stack("main", 1, "default:axe_stone"); i:set_stack("main", 2, "default:torch 4") end)
	core.register_on_mods_loaded(function() core.override_item("", {range = 5, tool_capabilities = {full_punch_interval = 0.9, max_drop_level = 0, damage_groups = {}, groupcaps = {
		crumbly = {times = {[2] = 3, [3] = 0.7}, uses = 0, maxlevel = 1}, snappy = {times = {[3] = 0.4}, uses = 0, maxlevel = 1}, oddly_breakable_by_hand = {times = {[1] = 3.5, [2] = 2, [3] = 0.7}, uses = 0}}}}) end)
end

-- ---- Neues Quartier: Wie viel der freien Wiese ist grün, bebaut, Weg oder Wasser? Es zählt, was man von oben sieht.
if W.modus == "quartier" then
	local X1, X2, Z1, Z2, HOCH, art = -40, 40, 12, 92, 40, {}
	local function sorte(id) -- g grün, w Wasser, l Luft oder durchsichtig Kleines, b alles andere
		if art[id] then return art[id] end
		local n = core.get_name_from_content_id(id); local d = core.registered_nodes[n] or {}; local g, a = d.groups or {}, "b"
		if n == "air" or n == "ignore" or d.drawtype == "airlike" or g.torch or n:find("sign_") then a = "l" elseif g.water then a = "w"
		elseif g.leaves or g.leafdecay or g.tree or g.sapling or g.flora or g.flower or g.grass or g.plant or g.soil or g.spreading_dirt_type or n:find("dirt") then a = "g" end
		art[id] = a; return a
	end
	-- Gibt zurück, was in den Reihen z1 bis z2 steht. Ein Haus ist, was mindestens zwei Blöcke hoch ist, alles Flachere ist Weg oder Platz.
	function W.zaehle_reihen(z1, z2, lies)
		local n = {g = 0, w = 0, h = 0, p = 0}
		for z = z1, z2 do for x = X1, X2 do
			local was
			for h = HOCH, 0, -1 do local id, name = lies(x, B + h, z); local a = sorte(id); if a ~= "l" then
				if h == 0 and a == "b" and (x % 10 == 0 and (z - 12) % 10 == 0) and (name or core.get_name_from_content_id(id)) == "wool:yellow" then a = "g" end -- Messpunkte im Gras
				was = a == "b" and (h >= 2 and "h" or "p") or a; break end end
			n[was or "g"] = n[was or "g"] + 1
		end end
		return n
	end
	local summe, reihe = {}, Z1
	local function weiter()
		local z2 = math.min(reihe + 8, Z2)
		if #core.get_connected_players() > 0 and lager:get_string("gebaut") == W.modus then
			local vm = VoxelManip(); local a, b = vm:read_from_map({x = X1, y = B, z = reihe}, {x = X2, y = B + HOCH, z = z2}); local f, d = VoxelArea:new({MinEdge = a, MaxEdge = b}), vm:get_data()
			local n = W.zaehle_reihen(reihe, z2, function(x, y, z) return d[f:index(x, y, z)] end); summe[reihe] = n; reihe = z2 >= Z2 and Z1 or z2 + 1
			if reihe == Z1 then local g = {g = 0, w = 0, h = 0, p = 0}; for _, t in pairs(summe) do for k, v in pairs(t) do g[k] = g[k] + v end end
				local ganz = (X2 - X1 + 1) * (Z2 - Z1 + 1); local function pz(v) return math.floor(v / ganz * 100 + .5) .. " %" end
				W.zeile = "Wiese von oben:  Grün " .. pz(g.g) .. "   Häuser " .. pz(g.h) .. "   Wege und Plätze " .. pz(g.p) .. (g.w > 0 and "   Wasser " .. pz(g.w) or ""); W.zeile_kurz = W.zeile:gsub("^Wiese von oben:  ", ""):gsub("Wege und Plätze", "Wege") end
		end
		core.after(1, weiter)
	end
	core.after(4, weiter)
end

-- ---- Was in dieser Welt gilt: erlaubte Blöcke, Anzeige, Frage zum Start, geschützter Eingang
if W.modus ~= "" then
	local LEITUNG = "lehrkraft"
	local darf, reihe = {}, {}
	for n in (core.settings:get("blattwerk_bloecke") or ""):gmatch("%S+") do if core.registered_items[n] then darf[n] = true; table.insert(reihe, n) else core.log("error", "[blattwerk] unbekannter Block " .. n) end end
	if #reihe > 0 then
		core.register_on_mods_loaded(function()
			for name, d in pairs(core.registered_items) do
				local g = d.groups or {}
				if name ~= "" and not darf[name] and g.not_in_creative_inventory ~= 1 then g = table.copy(g); g.not_in_creative_inventory = 1; core.override_item(name, {groups = g, _bw_verborgen = true}) end
			end
		end)
		local alt = core.item_place_node
		function core.item_place_node(stapel, spieler, ...)
			local n = spieler and spieler:is_player() and spieler:get_player_name() or ""
			if n ~= "" and n ~= LEITUNG and not darf[stapel:get_name()] then core.chat_send_player(n, "Diesen Block gibt es in dieser Welt nicht."); return stapel, nil end
			return alt(stapel, spieler, ...)
		end
		if W.modus ~= "bauroboter" and W.modus ~= "wald" then core.register_on_newplayer(function(sp) for i = 1, math.min(8, #reihe) do sp:get_inventory():set_stack("main", i, reihe[i]) end end) end
	end
	local alt = core.is_protected
	function core.is_protected(pos, name)
		if name ~= LEITUNG and W.start and math.abs(pos.x) <= 17 and math.abs(pos.z - (W.start.z + 12)) <= 5 then return true end
		return alt(pos, name)
	end
	local ort, tafeln = core.settings:get_bool("blattwerk_ort", false), {}
	-- Auf Handys und Tablets ist weniger Platz: kleinere Schrift, die Zeile mittig über der Leiste
	local function finger(n) local i = core.get_player_window_information and core.get_player_window_information(n); return i and i.touch_controls or false end
	core.register_on_joinplayer(function(sp)
		local n = sp:get_player_name()
		tafeln[n] = {t = "", hud = sp:hud_add({type = "text", position = {x = 0, y = 1}, offset = {x = 18, y = -84}, alignment = {x = 1, y = -1}, number = 0xFFFFFF, text = "", size = {x = 1.4, y = 1.4}, style = 1, z_index = 800})}
		core.after(1, function()
			local s1 = core.get_player_by_name(n); if not s1 or not tafeln[n] then return end; local l, f = {}, finger(n)
			if f then tafeln[n].finger = true; local h = tafeln[n].hud; s1:hud_change(h, "position", {x = 0.5, y = 1}); s1:hud_change(h, "offset", {x = 0, y = -78}); s1:hud_change(h, "alignment", {x = 0, y = -1}); s1:hud_change(h, "size", {x = 1.4, y = 1.4}) end
			table.insert(l, s1:hud_add({type = "text", position = {x = 0.5, y = 0.16}, alignment = {x = 0, y = 0}, number = 0xFFC83D, text = core.settings:get("blattwerk_titel") or "", size = f and {x = 3, y = 3} or {x = 3, y = 3}, style = 1, z_index = 850}))
			table.insert(l, s1:hud_add({type = "text", position = {x = 0.5, y = 0.16}, offset = {x = 0, y = f and 42 or 52}, alignment = {x = 0, y = 0}, number = 0xFFFFFF, text = core.wrap_text(core.settings:get("blattwerk_frage") or "", f and 45 or 60), size = f and {x = 1.4, y = 1.4} or {x = 1.6, y = 1.6}, z_index = 850}))
			core.after(12, function() local s2 = core.get_player_by_name(n); if s2 then for _, h in ipairs(l) do s2:hud_remove(h) end end end)
		end)
	end)
	core.register_on_leaveplayer(function(sp) tafeln[sp:get_player_name()] = nil end)
	local function zeige()
		for _, sp in ipairs(core.get_connected_players()) do
			local e, z = tafeln[sp:get_player_name()], {}
			if ort then local p = sp:get_pos(); table.insert(z, ("x = %d   z = %d   Höhe %d"):format(math.floor(p.x + .5), math.floor(p.z + .5), math.floor(p.y + .5) - B - 1)) end
			if W.zeile then table.insert(z, e and e.finger and W.zeile_kurz or W.zeile) end
			if W.zeile_fuer then local t = W.zeile_fuer(sp:get_player_name()); if t then table.insert(z, t) end end
			local t = table.concat(z, "\n")
			if e and e.t ~= t then e.t = t; sp:hud_change(e.hud, "text", t) end
		end
		core.after(0.4, zeige)
	end
	core.after(1, zeige)
end
