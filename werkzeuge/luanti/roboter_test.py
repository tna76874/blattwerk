"""Prüft die Regeln des Bauroboters (mod/roboter.lua) in einem echten Lua-Kern, ohne Luanti. Aufruf: uv run --no-project --with lupa python werkzeuge/luanti/roboter_test.py"""
import re
from pathlib import Path
from lupa import lua51 as L
lua=L.LuaRuntime(unpack_returned_tuples=True); g=lua.globals(); n=0; H=Path(__file__).parent
def ok(b,t):
    global n; n+=1
    if not b: raise SystemExit('FEHLER: '+t)
lua.execute(r'''
bw_leitet=function(n) return n=="chefin" end -- absichtlich anders benannt: Rechte hängen an der Rolle
NODES={}; FORM={}; CHAT={}; LAG={}; RUHT=false; LOG={}; RUF={}
local function k(p) return p.x..","..p.y..","..p.z end
vector={distance=function(a,b) return math.sqrt((a.x-b.x)^2+(a.y-b.y)^2+(a.z-b.z)^2) end}
local function sp(n) return {name=n,get_player_name=function() return n end,is_player=function() return true end,get_pos=function() return {x=n=="ben" and 24 or 0,y=9,z=-20} end,set_pos=function(_,p) HIN=p end,set_look_horizontal=function() end,set_look_vertical=function() end} end
SP={ada=sp("ada"),ben=sp("ben"),cem=sp("cem"),chefin=sp("chefin")}
core={registered_nodes=setmetatable({air={buildable_to=true},gras={buildable_to=true}},{__index=function() return {} end}),
 get_mod_storage=function() return {get_string=function(_,x) return LAG[x] or "" end,set_string=function(_,x,v) LAG[x]=v end} end,formspec_escape=function(t) return t end,
 is_protected=function(p,n) return not ((n=="ada" or n=="cem") and p.x<10 or n=="ben" and p.x>20) end,register_on_protection_violation=function() end,register_on_player_receive_fields=function(f) EMPF=f end,
 register_on_leaveplayer=function() end,register_on_joinplayer=function() end,register_on_mods_loaded=function() end,register_globalstep=function(f) SCHRITT=f end,register_entity=function(_,d) ENT=d end,add_entity=function() end,load_area=function() end,
 get_connected_players=function() return {} end,get_player_by_name=function(n) return SP[n] end,chat_send_player=function(n,t) table.insert(CHAT,n..": "..t) end,show_formspec=function(n,f) FORM[n]=f end,close_formspec=function(n) FORM[n]=nil end,
 get_node=function(p) return {name=NODES[k(p)] or "air"} end,set_node=function(p,x) NODES[k(p)]=x.name~="air" and x.name or nil end}
sfinv={register_page=function() end}
bw_welten={modus="bauroboter",plaetze={{x=0,z=0,r=6},{x=30,z=0,r=6}}}; bw_ruht=function() return RUHT end; bw_merke=function(n) table.insert(LOG,n) end; bw_nenne=function(n) return n end; bw_ruf=function(x) table.insert(RUF,x) end
function zaehl() local c=0; for _ in pairs(NODES) do c=c+1 end; return c end
function ruf(x) local gut,e=pcall(bw_roboter.tu,x); if gut then return e or {} end; return {fehler=type(e)=="table" and e.t or "ABSTURZ "..tostring(e)} end
''')
lua.execute((H/'mod/roboter.lua').read_text()); R=g.bw_roboter; r=R.alle[1]; t=lua.table_from
def tu(wer,was,**x): return g.ruf(t({'n':wer,'was':was,**x}))
def takt(k=200): [g.SCHRITT(.1) for _ in range(k)]
def baue(f,wer='ada',leer=True):
    if leer: tu(wer,'leeren')
    a=tu(wer,'los'); a=a if a['fehler'] else tu(wer,'folge',f=f); takt(); return a['fehler']
da=lambda a,h,v,x=0: g.NODES[f'{x-6+a},{8+h},{-6+v}']
ok('Öffne' in tu('ada','stand')['fehler'],'erst öffnen'); ok(not tu('ada','auf')['fehler'] and g.FORM['ada'] and g.RUF[1]['robo']=='auf' and g.RUF[1]['n']=='ada','öffnen'); s=tu('ada','stand'); ok(s['team']=='Team Rot' and 'setze' in s['text'],'Stand')
ok(not baue('RvGvB') and [da(0,1,v) for v in range(4)]==['wool:red','wool:yellow','wool:blue',None],'Reihe'); ok(all(x=='ada' for x in g.LOG.values()) and len(g.LOG)==3,'Verlauf nennt das Kind')
ok(not baue('rRvRhG') and da(1,2,0)=='wool:yellow' and da(1,1,0)=='wool:red' and r.h==2,'hoch'); ok(tu('ada','karte')['bloecke']=='010R110R120G' and tu('ada','karte')['seite']==13,'Karte'); baue('Rnv'); ok(g.zaehl()==0,'entfernen')
g.NODES['-6,9,-6']='gras'; ok(tu('ada','karte')['bloecke']=='','Gras zählt nicht')
baue('Rz'); ok(tu('ada','folge',f='v')['fehler']=='Hier endet euer Platz.','Rand kommt beim nächsten Mal zurück'); baue('hhRtv',leer=True); ok(r.h==3 and r.v==0,'nicht durch den eigenen Block nach unten')
for f in ['x','v;','R'*1001,'ä']: ok('nicht lesen' in baue(f),'Unsinn '+f[:3])
ok(tu('ada','quatsch')['fehler'] and tu('zoe','auf')['fehler'],'unbekannt'); ok('Roboter von Team Rot' not in str(tu('ben','auf')['fehler']) and tu('ben','stand')['team']=='Team Blau','ben hat seinen eigenen')
g.ENT.on_rightclick(t({'i':1}),g.SP['ben']); ok('Team Rot' in g.CHAT[len(g.CHAT)] and tu('ben','stand')['team']=='Team Blau','fremder Roboter öffnet nicht'); g.ENT.on_rightclick(t({'i':1}),g.SP['cem']); ok(tu('cem','stand')['andere'][1]=='ada','sieht, wer noch da ist')
tu('ada','los'); tu('ada','folge',f='v'*5); ok('ada lässt' in tu('cem','los')['fehler'],'nicht zu zweit zugleich'); takt(); ok(not tu('cem','los')['fehler'],'danach schon'); ok('Start' in tu('ada','folge',f='v')['fehler'] or 'cem' in tu('ada','folge',f='v')['fehler'],'abgelöst'); takt()
tu('ada','text',text='vor()'); ok(tu('cem','stand')['text']=='vor()' and g.LAG['robo1']=='vor()','ein Programm je Team')
tu('ada','los'); tu('ada','folge',f='vvvv'); g.RUHT=True; takt(50); ok(r.v==0,'Pause hält an'); ok(tu('ada','folge',f='v')['fehler']=='Gerade ist Pause.','Pause nimmt nichts an'); g.RUHT=False; takt(); ok(r.v==4,'läuft weiter')
baue('R'); tu('ada','los'); tu('ada','folge',f='vR'*3); tu('ada','los'); ok(g.zaehl()==4 and r.v==0,'neuer Lauf bringt den alten zu Ende'); tu('ada','leeren'); tu('ada','los'); tu('ada','folge',f='v'*10); tu('ada','halt'); takt(); ok(r.v==0,'angehalten'); ok(g.core.is_protected(t({'x':0,'y':9,'z':0}),'ada'),'nicht von Hand')
g.EMPF(g.SP['ada'],'blattwerk:roboter',t({'quit':'true'})); ok(g.RUF[len(g.RUF)]['robo']=='zu' and not list(tu('cem','stand')['andere'].values()),'Esc schließt')
ts=(H.parent.parent/'src/luanti/bauwelt.ts').read_text(); ok(set(re.findall(r": '([A-Z])'",ts.split('BLOCK')[1].split('}')[0]))==set(re.findall(r"(\w) = \"",(H/'mod/roboter.lua').read_text().split('local BLOCK = {')[1].split('}')[0])),'gleiche Zeichen in TypeScript und Lua')
print('geprüft',n)
