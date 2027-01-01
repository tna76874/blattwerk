"""Spielt die Regeln des Spielstaats (mod/staat.lua, mod/rathaus.lua) in einem echten Lua-Kern durch, ohne Luanti.\nAufruf: uv run --no-project --with lupa python werkzeuge/luanti/staat_test.py"""
import json,sys
from lupa import lua51 as L
lua=L.LuaRuntime(unpack_returned_tuples=True); g=lua.globals()
B=str(__import__('pathlib').Path(__file__).parent/'mod')+'/'
def zu(t):
    if L.lua_type(t)!='table': return t
    k=list(t.keys())
    if not k: return None
    if all(isinstance(x,(int,float)) for x in k): return [zu(t[i+1]) for i in range(len(k))]
    return {str(x):zu(t[x]) for x in k}
def ab(x):
    if isinstance(x,dict): return lua.table_from({k:ab(v) for k,v in x.items() if v is not None})
    if isinstance(x,list): return lua.table_from([ab(v) for v in x])
    return x
g.py_w=lambda t: json.dumps(zu(t)); g.py_r=lambda s: ab(json.loads(s))
lua.execute(r'''
bw_leitet=function(n) return n=="chefin" end -- absichtlich anders benannt: Rechte hängen an der Rolle
JETZT=1000; os.time=function() return JETZT end
SP={}; LAG={}; CHAT={}; FORM={}; EMPF=nil; NODES={}
core={registered_items=setmetatable({},{__index=function(_,k) return {description=k} end}),
 get_mod_storage=function() return {get_string=function(_,k) return LAG[k] or "" end,set_string=function(_,k,v) LAG[k]=v end} end,
 write_json=py_w,parse_json=py_r,chat_send_player=function(n,t) table.insert(CHAT,n..": "..t) end,chat_send_all=function(t) table.insert(CHAT,t) end,
 get_connected_players=function() local l={} for _,s in pairs(SP) do table.insert(l,s) end return l end,get_player_by_name=function(n) return SP[n] end,
 is_protected=function() return false end,register_on_protection_violation=function() end,register_on_player_receive_fields=function(f) EMPF=f end,
 register_on_leaveplayer=function() end,register_on_joinplayer=function() end,register_globalstep=function() end,register_on_shutdown=function() end,after=function() end,
 register_node=function(n,d) NODES[n]=d end,is_creative_enabled=function() return true end,close_formspec=function() end,show_formspec=function(n,_,t) FORM[n]=t end,
 formspec_escape=function(t) return (t:gsub("([%[%];,\\$])","\\%1")) end,strip_colors=function(t) return t end,get_translated_string=function(_,t) return t end}
function ItemStack(s) local n,c=s:match("^(%S*)%s*(%d*)"); return {is_empty=function() return n=="" end,to_string=function() return s end,get_name=function() return n end,get_count=function() return tonumber(c) or 1 end} end
sfinv={register_page=function(_,d) SFSEITE=d end,make_formspec=function(_,_,t) return t end,get_or_create_context=function() return {} end,set_player_inventory_formspec=function() end}
bw_welten={modus="staat",plaetze={{x=0,z=0,r=5},{x=20,z=0,r=5}}}
function komm(n) local hand="default:wood 5"; SP[n]={inv={},get_player_name=function() return n end,get_wielded_item=function() return ItemStack(hand) end,set_wielded_item=function() hand="" end,
 get_inventory=function() return {room_for_item=function() return true end,add_item=function(_,_,s) table.insert(SP[n].inv,s:to_string()) end} end} end
''')
for f in ('staat.lua','rathaus.lua'): lua.execute(open(B+f).read())
S=g.bw_staat; T=S.tu; D=lambda: S.sicht.d()
t=lua.table_from
def tu(w,n,**f): return T[w](n,t(f))
n=0
def ok(b,was):
    global n; n+=1
    if not b: sys.exit('FEHLER: '+str(was))
for k in ['ada','ben','cem','dea','eva','chefin']: g.komm(k)
S.richte(t({'an':True,'form':'demokratie','start':50,'monat':5}))
summe=lambda: sum(D().konto[k] for k in D().konto)+D().kasse
s0=summe(); ok(s0==500+250,'Start'); ok(D().konto['chefin'] is None,'Lehrkraft kein Konto')
ok(tu('zahle','ada',an='ben',betrag='20') is None and D().konto['ada']==30 and D().konto['ben']==68 and D().kasse==502,'Steuer')
for b in ['-5','1.5','x','99','0','1e9','nan','inf']: ok(tu('zahle','ada',an='ben',betrag=b),'Betrag '+b)
ok(tu('zahle','ada',an='ada',betrag='5'),'an sich'); ok(tu('zahle','ada',an='fremd',betrag='5'),'fremd')
ok(tu('kaufe','ada',ware='default:mese'),'Ware'); ok(tu('kaufe','ada',ware='default:wood') is None,'kaufen')
ok(tu('biete','ada',preis='7') is None,'biete'); m=D().markt[1].id; ok(tu('nimm','ben',id=str(m)) is None and len(D().markt)==0,'Markt'); ok(tu('nimm','cem',id=str(m)),'weg'); ok(summe()==s0,'Geld bleibt gleich')
# Wahl
ok(S.wahl('regierung'),'kein Rat'); ok(S.wahl('rat',3) is None,'Wahl'); ok(tu('waehle','ada',wen='ben'),'zu früh')
for k in ['ada','ben','cem','dea']: tu('kandidiere',k,text='Für faire Regeln')
S.weiter(); 
for a,b in [('ada','ben'),('ben','ben'),('cem','ada')]: ok(tu('waehle',a,wen=b) is None,'Stimme')
ok(tu('waehle','ada',wen='ben'),'doppelt'); ok(tu('waehle','chefin',wen='ben'),'Lehrkraft stimmt nicht')
S.sichere(); roh=g.LAG['staat']; w=json.loads(roh)['wahl']; ok('ada' in w['hat'] and 'wen' not in roh,'geheim'); S.lade(); ok(D().wahl.zahl['ben']==2,'geladen')
tu('waehle','dea',wen='cem'); tu('waehle','eva',wen='cem'); rat=sorted(D().rat.values()); ok(rat==['ada','ben','cem'] and D().wahl is None,'Rat '+str(rat))
ok(S.wahl('regierung') is None,'Reg'); [tu('kandidiere',k,text='x') for k in ['dea','eva','ben']]; S.weiter(); ok(tu('waehle','eva',wen='dea'),'nur Rat')
tu('waehle','ada',wen='dea'); tu('waehle','ben',wen='eva'); tu('waehle','cem',wen='ben'); ok(D().wahl and D().wahl.stich,'Stichwahl'); kand=list(D().wahl.kand.keys()); ok(len(kand)==2,'zwei')
for k in ['ada','ben','cem']: tu('waehle',k,wen=kand[0])
ok(D().regierung==kand[0],'Regierung'); S.leite(t({'was':'amt','art':'regierung','n':'dea'})); S.leite(t({'was':'amt','art':'gericht','n':'eva'}))
# Gesetze
ok(tu('antrag','dea',art='steuer',wert='90'),'Grenze'); ok(tu('antrag','eva',art='steuer',wert='20') is None,'Antrag'); a=D().antraege[1]; ok(not a.ende,'Unterschrift nötig'); tu('unterstuetze','dea',id=str(a.id)); ok(a.ende,'genug')
ok(tu('stimme','eva',id=str(a.id),ja=True),'nur Rat'); tu('stimme','ada',id=str(a.id),ja=True); tu('stimme','ben',id=str(a.id),ja=True); tu('stimme','cem',id=str(a.id),ja=False); ok(D().regel.steuer==20 and len(D().antraege)==0,'Gesetz')
tu('antrag','ada',art='text',text='Ä'*200); a=D().antraege[1]; a.text.encode(); ok(len(a.text.encode())<=140,'Länge'); [tu('stimme',k,id=str(a.id),ja=True) for k in ['ada','ben','cem']]; ok(len(D().gesetze)==1,'Text')
# Gericht
ok(tu('klage','ada',gegen='ben',text='Haus kaputt') is None,'Klage'); k=D().klagen[1]; ok(tu('urteile','ada',id=str(k.id),text='x',ja=True),'nur Gericht'); ok(tu('urteile','eva',id=str(k.id),text='Schuld',ja=True,betrag='10'),'erst hören'); tu('antworte','ben',id=str(k.id),text='War ein Versehen'); ok(tu('urteile','eva',id=str(k.id),text='',ja=True),'Grund'); v=D().konto['ben']; ok(tu('urteile','eva',id=str(k.id),text='Schaden ersetzen',ja=True,betrag='10') is None and D().konto['ben']==v-10,'Urteil')
tu('klage','cem',gegen='gesetz',gesetz=str(D().gesetze[1].id),text='ungerecht'); tu('urteile','eva',id=str(D().klagen[1].id),text='Verstößt gegen Grundrecht 5',ja=True); ok(len(D().gesetze)==0,'aufgehoben')
# Arbeit, Land, Schutz
ok(tu('auftrag','ada',text='Brücke',lohn='30'),'nur Regierung'); tu('auftrag','dea',text='Brücke',lohn='30'); a=D().arbeit[1]; P=lambda x,n: g.core.is_protected(t({'x':x,'y':1,'z':0}),n)
ok(P(50,'cem'),'Gemeindeland zu'); tu('uebernimm','cem',id=str(a.id)); ok(not P(50,'cem'),'mit Auftrag'); ok(tu('uebernimm','ben',id=str(a.id)),'schon'); v=D().konto['cem']; tu('bezahle','dea',id=str(a.id)); ok(D().konto['cem']==v+30 and P(50,'cem'),'Lohn')
ok(P(0,'ben'),'frei gesperrt'); ok(tu('land','ben',id='1') is None and not P(0,'ben') and P(0,'ada'),'Land'); ok(tu('land','ben',id='2'),'nur eins'); tu('mitbauen','ben',an='ada'); ok(not P(0,'ada'),'mit'); ok(not P(0,'chefin'),'Lehrkraft'); ok(tu('land','ada',id='9'),'gibt es nicht')
s1=summe(); S.tick(301); ok(summe()==s1 and D().monat==1,'Monat'); D().kasse=0; S.tick(301); ok(summe()==s1-(s1-sum(D().konto[k] for k in D().konto)) and 'nicht für alle' in D().chronik[len(D().chronik)][2],'arme Kasse')
S.sichere(); S.lade(); ok(not P(0,'ada') and P(0,'cem'),'Land geladen')
# Fristen
S.wahl('frage',None,'Mehr Bäume?'); g.JETZT=2000; S.tick(1); ok(D().wahl is None,'Frist')
# alle Seiten für alle
tu('klage','ada',gegen='ben',text='x]y;z'); tu('antrag','ada',art='text',text='a[b],c'); S.wahl('rat',2); tu('kandidiere','ada',text='q'); tu('auftrag','dea',text='Turm',lohn='5'); g.komm('ada'); tu('biete','ada',preis='3')
for ph in (0,1):
    for who in ['ada','ben','cem','dea','eva','chefin']:
        for s in 'start geld laden markt arbeit land wahl gesetze gericht chronik'.split():
            S.zeige(who,s); f=g.FORM[who]; ok(f and 'nil' not in f and f.replace('\\[','').replace('\\]','').count('[')==f.replace('\\[','').replace('\\]','').count(']'),who+' '+s)
    S.weiter()
def feld(n,seite,**f): S.zeige(n,seite); g.EMPF(g.SP[n],'blattwerk:rathaus',t(f)); return g.FORM[n]
D().konto['ada']=100; feld('ada','geld',tu_zahle='x',an='1',betrag='10',zweck='Brot'); ok(D().konto['ada']==90,'Formular'); ok('Erledigt' in g.FORM['ada'],'Meldung')
v=len(D().antraege); feld('chefin','gesetze',tu_antrag='x',art='1',text='hallo'); ok(len(D().antraege)==v,'Lehrkraft schaut zu')
feld('ada','gesetze',tu_antrag='x',art='2',wert='30',text=''); ok(len(D().antraege)==v+1 and D().antraege[v+1].art=='steuer','Auswahl')
ok(not g.core.is_creative_enabled('ada') and g.core.is_creative_enabled('chefin'),'kreativ'); 
for form in ['los','direkt','allein']:
    S.leite(t({'was':'neu'})); S.richte(t({'an':True,'form':form})); S.wahl('rat',2); ok((len(D().rat)==2)==(form=='los'),form)
S.leite(t({'was':'neu'})); S.leite(t({'was':'amt','art':'regierung','n':'ada'})); tu('antrag','ada',art='steuer',wert='50'); ok(D().regel.steuer==50,'Alleinherrschaft'); tu('antrag','ben',art='steuer',wert='0'); ok(tu('stimme','ben',id=str(D().antraege[1].id),ja=True),'nur eine Person'); tu('stimme','ada',id=str(D().antraege[1].id),ja=False); ok(D().regel.steuer==50 and len(D().antraege)==0,'abgelehnt')
# Geld von der Lehrkraft: absolut, in Prozent, an alle, eine Person oder die Kasse
S.richte(t({'an':True,'form':'demokratie'})); S.leite(t({'was':'neu'})); D().konto=t({'ada':100,'ben':15,'cem':0}); D().kasse=50
geld=lambda **x: S.leite(t({'was':'geld',**x})); K=lambda: (D().konto['ada'],D().konto['ben'],D().konto['cem'],D().kasse)
ok(not geld(n='alle',betrag=10,art='taler') and K()==(110,25,10,50),'allen geben'); ok(not geld(n='alle',betrag=20,art='taler',nimm=True,kasse=True) and K()==(90,5,0,100),'einziehen, nie unter null, in die Kasse')
ok(not geld(n='alle',betrag=10,art='prozent',nimm=True) and K()==(81,4,0,100),'Prozent einziehen'); ok(not geld(n='ada',betrag=100,art='prozent') and K()==(162,4,0,100),'verdoppeln'); ok(not geld(n='ben',betrag=100,art="taler",kasse=True) and K()==(162,104,0,0),'aus der Kasse')
ok('nur 0 Taler' in geld(n='ben',betrag=1,art='taler',kasse=True) and K()==(162,104,0,0),'Kasse leer'); ok(not geld(n='kasse',betrag=40,art='taler') and not geld(n='kasse',betrag=50,art='prozent',nimm=True) and K()[3]==20,'Kasse selbst')
ok(all(geld(n='ada',**x) for x in [dict(betrag=0),dict(betrag=-5),dict(betrag=1.5),dict(betrag=101,art='prozent'),dict(betrag=10000)]) and geld(n='xyz',betrag=1) and geld(n='cem',betrag=50,art='prozent') and K()==(162,104,0,20),'Unsinn ändert nichts')
json.loads(json.dumps(zu(S.stand()))); S.richte(None); ok(not S.an and not P(50,'ada'),'aus'); print('geprüft',n)
