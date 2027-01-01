"""Prüft Budget (mod/budget.lua), Flächenzähler und Sammelregel (mod/welten.lua) in einem echten Lua-Kern, ohne Luanti. Aufruf: uv run --no-project --with lupa python werkzeuge/luanti/welten_test.py"""
import json, re
from pathlib import Path
from lupa import lua51 as L
H=Path(__file__).parent; n=0
def ok(b,t):
    global n; n+=1
    if not b: raise SystemExit('FEHLER: '+t)
def kern(modus):
    lua=L.LuaRuntime(unpack_returned_tuples=True); g=lua.globals(); g.MODUS=modus; g.pj=lambda s: lua.table_from(json.loads(s),recursive=True) if s!='null' else None; g.EINST=''
    def plan(t):
        k=list(t.keys())
        if k and all(isinstance(x,int) for x in k) and sorted(k)==list(range(1,len(k)+1)): return [plan(t[i]) if L.lua_type(t[i])=='table' else t[i] for i in sorted(k)]
        return {str(a):(plan(b) if L.lua_type(b)=='table' else b) for a,b in t.items()}
    g.wj=lambda t: json.dumps(plan(t))
    lua.execute(r'''
bw_leitet=function(n) return n=="chefin" end -- absichtlich anders benannt: Rechte hängen an der Rolle
LAG={}; SEITE=nil; NEU={}; LISTE={}; UEBER={}
local still=function() end
core=setmetatable({parse_json=pj,write_json=wj,formspec_escape=function(t) return t end,colorize=function(_,t) return t end,wrap_text=function(t) return t end,
 get_mod_storage=function() return {get_string=function(_,x) return LAG[x] or "" end,set_string=function(_,x,v) LAG[x]=v end} end,
 explode_textlist_event=function(t) return {type="CHG",index=tonumber(t)} end,registered_nodes={},registered_items={},settings={get=function(_,k) return k=="blattwerk_modus" and MODUS or nil end,get_bool=function() return false end},
 is_creative_enabled=function() return true end,register_on_newplayer=function(f) table.insert(NEU,f) end,register_on_mods_loaded=still,override_item=still,after=still,is_protected=function() return false end},{__index=function() return still end})
sfinv={get_homepage_name=function() return 'alt' end,register_page=function(_,s) SEITE=s end,make_formspec=function(_,_,t) return t end,set_player_inventory_formspec=still}
function sp(n,x,z) return {get_player_name=function() return n end,get_pos=function() return {x=x or 0,y=9,z=z or 0} end,get_inventory=function() return {set_list=function() LISTE={} end,set_stack=function(_,_,i,s) LISTE[i]=s end} end,set_look_horizontal=still,set_look_vertical=still} end
''')
    return lua,g
# Budget
lua,g=kern('dorfzukunft'); lua.execute('bw_welten={modus="dorfzukunft"}'); lua.execute((H/'mod/budget.lua').read_text()); M=g.bw_budget; S=g.SEITE; t=lua.table_from
def tu(wer,**f): S.on_player_receive_fields(S,g.sp(wer,12.4,30.6),None,t(f)); return S.get(S,g.sp(wer),None)
ok('Welches Team' in S.get(S,g.sp('ada'),None),'erst Team wählen'); x=tu('ada',team_1='Team Rot'); ok('Team Rot: noch 1000 von 1000' in x and 'Windrad  400' in x,'Start')
ok('noch 600' in tu('ada',buche_3='x'),'Windrad'); tu('ben',team_1='x'); x=tu('ben',buche_2='x'); ok('noch 300' in x and '(x 12, z 31)' in x,'gemeinsame Kasse mit Ort'); ok('reicht es nicht' in tu('ada',buche_3='x') and M.rest(1)==300,'nicht überziehen')
tu('cem',team_2='x'); ok(M.rest(2)==1000,'andere Kasse'); ok(M.streiche('cem',1)[0],'fremde Maßnahme bleibt'); ok('noch 700' in tu('ada',liste='1',streiche='x'),'streichen gibt Geld zurück'); ok('Tippe zuerst' in tu('ada',streiche='x'),'ohne Auswahl')
ok('nur die Lehrkraft' in tu('ada',stelle='x',geld='5000') and M.daten().geld==1000,'Kind ändert Budget nicht')
for b in ['0','-5','abc','nan','inf','']: tu('chefin',stelle='x',geld=b); ok(M.daten().geld==1000,'Unsinn '+b)
ok('1500 Taler' in tu('chefin',stelle='x',geld='1500') and M.rest(1)==1200,'Lehrkraft setzt Budget'); ok('Rot: 1200 übrig, 1 Maßnahmen' in tu('chefin',sicht='2'),'Übersicht'); ok('Team Blau' in tu('chefin',sicht='2'),'anderes Team ansehen')
ok(g.bw_welten.zeile_fuer('ada')=='Team Rot: noch 1200 von 1500 Talern' and g.bw_welten.zeile_fuer('chefin') is None,'Anzeige'); ok(M.buche('ada',99,0,0)[0] and M.buche('zoe',1,0,0)[0],'unbekannt')
H1=g.sfinv.get_homepage_name; ok(H1(g.sp('zoe'))=='blattwerk:budget' and H1(g.sp('ada'))=='alt','Rucksack beginnt mit dem Budget'); lager=g.LAG['budget']; lua2,g2=kern('dorfzukunft'); g2.LAG['budget']=lager; lua2.execute('bw_welten={modus="dorfzukunft"}'); lua2.execute((H/'mod/budget.lua').read_text()); ok(g2.bw_budget.rest(1)==1200 and g2.bw_budget.daten().team['ben']==1,'nach dem Neustart noch da')
preise=dict(re.findall(r'\{"([^"]+)", (\d+)\}',(H/'mod/budget.lua').read_text())); ok(len(preise)==7,'sieben Maßnahmen')
# Flächen
lua,g=kern('quartier'); lua.execute('''NAMEN={[0]="air","default:dirt_with_grass","default:stone_block","default:brick","default:leaves","default:river_water_source","wool:yellow","default:torch","default:tree"}
core.get_name_from_content_id=function(i) return NAMEN[i] end
core.registered_nodes={["default:dirt_with_grass"]={groups={soil=1}},["default:leaves"]={groups={leaves=1}},["default:river_water_source"]={groups={water=3}},["default:tree"]={groups={tree=1}},["default:torch"]={groups={torch=1}}}
F={}; function setz(x,h,z,i) F[x..","..h..","..z]=i end; function lies(x,y,z) return F[x..","..(y-8)..","..z] or (y==8 and 1 or 0) end'''); lua.execute((H/'mod/welten.lua').read_text())
Z=lambda: g.bw_welten.zaehle_reihen(12,20,g.lies); z=Z(); ok(z.g==81*9 and z.h==0,'leere Wiese ist grün'); g.setz(0,0,12,6); ok(Z().g==729,'Messpunkt zählt als Gras'); g.setz(1,0,12,6); ok(Z().p==1,'anderes Gelb nicht')
g.setz(2,0,12,2); g.setz(3,1,12,2); g.setz(4,1,12,3); g.setz(4,2,12,3); g.setz(5,0,12,5); g.setz(6,0,12,2); g.setz(6,5,12,4); g.setz(7,1,12,7); z=Z(); ok((z.p,z.h,z.w)==(3,1,1) and z.g+z.p+z.h+z.w==729,f'Weg, Haus, Wasser, Baum über Weg, Fackel {z.p,z.h,z.w}')
# Wald
lua,g=kern('wald'); lua.execute((H/'mod/welten.lua').read_text()); ok(not g.core.is_creative_enabled('ada') and g.core.is_creative_enabled('chefin') and g.core.is_creative_enabled(''),'nur die Lehrkraft hat alles')
for f in g.NEU.values(): f(g.sp('ada'))
ok('axe' in g.LISTE[1] and 'tree' not in str(list(g.LISTE.values())),'Start mit Beil, ohne Holz')
print('geprüft',n)
