# Generates verbs/data.json with the vidyut Paninian generator (pip install vidyut).
import json,sys
from vidyut.prakriya import *
from vidyut.lipi import transliterate,Scheme
v=Vyakarana();G=Gana;S=Sanadi
def I(s): return transliterate(s,Scheme.Slp1,Scheme.Iast)
# name, upadesha, gana, class no., padas kept, passive?, base, -s, past, participle, -ing
R=[('bhū','BU',G.Bhvadi,1,'P',0,'become becomes became become becoming'),
('gam','ga\\mx~',G.Bhvadi,1,'P',0,'go goes went gone going'),
('dṛś','df\\Si~r',G.Bhvadi,1,'P',1,'see sees saw seen seeing'),
('sthā','zWA\\',G.Bhvadi,1,'P',0,'stand stands stood stood standing'),
('pā','pA\\',G.Bhvadi,1,'P',1,'drink drinks drank drunk drinking'),
('vad','vada~',G.Bhvadi,1,'P',1,'say says said said saying'),
('ji','ji\\',G.Bhvadi,1,'P',1,'conquer conquers conquered conquered conquering'),
('smṛ','smf\\',G.Bhvadi,1,'P',1,'remember remembers remembered remembered remembering'),
('śru','Sru\\',G.Bhvadi,1,'P',1,'hear hears heard heard hearing'),
('labh','qula\\Ba~\\z',G.Bhvadi,1,'A',1,'obtain obtains obtained obtained obtaining'),
('vand','vadi~\\',G.Bhvadi,1,'A',1,'salute salutes saluted saluted saluting'),
('sev','zevf~\\',G.Bhvadi,1,'A',1,'serve serves served served serving'),
('bhāṣ','BAza~\\',G.Bhvadi,1,'A',1,'speak speaks spoke spoken speaking'),
('nī','RI\\Y',G.Bhvadi,1,'PA',1,'lead leads led led leading'),
('pac','qupa\\ca~^z',G.Bhvadi,1,'PA',1,'cook cooks cooked cooked cooking'),
('yaj','ya\\ja~^',G.Bhvadi,1,'PA',1,'worship worships worshipped worshipped worshipping'),
('as','asa~',G.Adadi,2,'P',0,'be is was been being'),
('ās','Asa~\\',G.Adadi,2,'A',0,'sit sits sat sat sitting'),
('śī','SIN',G.Adadi,2,'A',0,'sleep sleeps slept slept sleeping'),
('brū','brUY',G.Adadi,2,'PA',1,'tell tells told told telling'),
('hu','hu\\',G.Juhotyadi,3,'P',1,'offer offers offered offered offering'),
('dā','qudA\\Y',G.Juhotyadi,3,'PA',1,'give gives gave given giving'),
('nṛt','nftI~',G.Divadi,4,'P',0,'dance dances danced danced dancing'),
('yudh','yu\\Da~\\',G.Divadi,4,'A',0,'fight fights fought fought fighting'),
('man','ma\\na~\\',G.Divadi,4,'A',1,'think thinks thought thought thinking'),
('āp','A\\px~',G.Svadi,5,'P',1,'reach reaches reached reached reaching'),
('likh','liKa~',G.Tudadi,6,'P',1,'write writes wrote written writing'),
('muc','mu\\cx~^',G.Tudadi,6,'PA',1,'release releases released released releasing'),
('chid','Ci\\di~^r',G.Rudhadi,7,'PA',1,'cut cuts cut cut cutting'),
('bhuj','Bu\\ja~',G.Rudhadi,7,'PA',1,'eat eats ate eaten eating'),
('kṛ','qukf\\Y',G.Tanadi,8,'PA',1,'do does did done doing'),
('jñā','jYA\\',G.Kryadi,9,'PA',1,'know knows knew known knowing'),
('krī','qukrI\\Y',G.Kryadi,9,'PA',1,'buy buys bought bought buying'),
('cur','cura~',G.Curadi,10,'PA',1,'steal steals stole stolen stealing'),
('kath','kaTa',G.Curadi,10,'PA',1,'narrate narrates narrated narrated narrating')]
L=['Lat','Lan','Lot','VidhiLin','Lrt','Lut','Lit','Lun','AshirLin','Lrn']
P=[Purusha.Prathama,Purusha.Madhyama,Purusha.Uttama];N=[Vacana.Eka,Vacana.Dvi,Vacana.Bahu]
PD={'P':DhatuPada.Parasmaipada,'A':DhatuPada.Atmanepada}
def clean(fs,l=''):
    o=[]
    for f in fs:
        if f[-1]=='d' and f[:-1]+'t' in fs: continue
        if f not in o:o.append(f)
    if l=='Lot' and len(o)>1: o=[f for f in o if not f.endswith('tāt')] or o
    return sorted(o,key=lambda f:1 if ('āmbabhūv' in f or 'āmās' in f) else 0)
def tin(d,pr,l,p,n,pd):
    return clean([I(x.text) for x in v.derive(Pada.Tinanta(d,pr,getattr(Lakara,l),p,n,**({'dhatu_pada':pd} if pd else {})))],l)
KR=[('ktvA','ktvā'),('tumun','tumun'),('kta','kta'),('ktavatu','ktavatu'),('Satf','śatṛ'),('SAnac','śānac'),('tavya','tavya'),('anIyar','anīyar'),('tfc','tṛc'),('lyuw','lyuṭ')]
out=[]
for nm,u,g,c,pads,ps,en in R:
    d=Dhatu.mula(u,g);r=dict(n=nm,c=c,e=en.split(),f={})
    for pd in pads: r['f'][pd]=[[tin(d,Prayoga.Kartari,l,p,n,PD[pd]) for p in P for n in N] for l in L]
    if ps: r['f']['K']=[[tin(d,Prayoga.Karmani,l,p,n,PD['A']) for p in P for n in N] for l in L]
    r['k']={}
    for k,t in KR:
        if (t=='śatṛ' and 'P' not in pads) or (t=='śānac' and 'A' not in pads): continue
        r['k'][t]=clean([I(x.text) for x in v.derive(Pratipadika.krdanta(d,getattr(Krt,k)))])
    r['d']={}
    for k,s,pd in (('caus',S.Ric,'P'),('des',S.san,None)):
        if nm in('as','brū') : continue
        o=[]
        for q in ([PD['P']] if pd else [PD['P'],PD['A']]):
            o+=[x for x in tin(d.with_sanadi([s]),Prayoga.Kartari,'Lat',P[0],N[0],q)]
        r['d'][k]=o
    out.append(r)
# put the textbook form first; keep at most two
def first(fs,want):
    for w in want:
        x=[f for f in fs if w(f)]
        if x: return (x+[f for f in fs if f not in x])
    return fs
for r in out:
    for m,t in r['f'].items():
        for i,l in enumerate(L):
            for j,c in enumerate(t[i]):
                c=[f for f in c if not(f.endswith('g') and f[:-1]+'k' in c)]
                if m=='K' and l!='Lit' and len(c)>1: c=[c[1],c[0]]+c[2:]
                w=[]
                if r['n']=='brū' and l=='Lat': w=[lambda f:f[0]=='b']
                if r['n']=='hu' and l=='Lit': w=[lambda f:f.startswith('juh') and 'vāñ' not in f and 'vām' not in f]
                if r['n']=='nṛt' and l in('Lrt','Lrn'): w=[lambda f:'nartiṣ' in f]
                if r['n']=='chid' and l in('Lat','Lan','Lot'): w=[lambda f:'ntt' in f or 'nddh' in f]
                if j==5 and m!='P' and l in('Lit','Lun','AshirLin'): w=[lambda f:'dhv' in f and 'ḍhv' not in f]
                if m=='P' and l=='Lit' and j==6: w=[lambda f:f==t[i][0][0]] 
                t[i][j]=first(c,w)[:1 if m=='K' and l=='Lit' else 2]
    r['d']={k:x[:1] if r['n'] in('sthā','vad') else [f for f in x if f!='mokṣate'][:2] for k,x in r['d'].items()}
    r['f']={m:[' '.join('/'.join(c) for c in x) for x in t] for m,t in r['f'].items()}
    r['k']={k:'/'.join(x) for k,x in r['k'].items()};r['d']={k:'/'.join(x) for k,x in r['d'].items()}
json.dump(out,open(sys.argv[1],'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
