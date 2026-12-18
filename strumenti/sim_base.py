# Funzioni comuni delle simulazioni D26-D27; lanciato da solo stampa le risposte giuste per variante.
import json,random,sys,statistics,collections
sys.path.insert(0,'/home/claude/millesimo/generatore')
import genera_carte as G
P='/home/claude/millesimo/generatore/'
A=json.load(open(P+'prototipo_finestra.json'))['carte']
B=json.load(open(P+'mazzo_storia_2.json'))['carte']
def Y(c): return G.anno_numerico(c['opzioni']['ABCD'.index(c['corretta'])])
cards=[(Y(c),c['epoca']) for c in A+B]
EP=collections.defaultdict(list)
for y,e in cards: EP[e].append(y)
R={e:(min(v),max(v)) for e,v in EP.items()}
slot=lambda w,y: sum(1 for a in w if y>a)
def est(kind,p,y,e,rnd):
    if kind=='epoca': lo,hi=R[e]; return rnd.uniform(lo,hi)
    if kind=='abs': return y+rnd.uniform(-p,p)
    if kind=='rel': d=max(5,(2026-y)*p); return y+rnd.uniform(-d,d)
def hit(var,kind,p,N=40000,seed=1):
    rnd=random.Random(seed);ok=0
    for _ in range(N):
        if var=='attuale':
            s=rnd.sample(cards,4)
        elif var=='epoca_carta':
            w=rnd.sample(cards,3); e=rnd.choice(w)[1]
            f=rnd.choice([c for c in cards if c[1]==e and c not in w]); s=w+[f]
        else: # tutto nella stessa epoca
            e=rnd.choice(list(EP)); s=rnd.sample([c for c in cards if c[1]==e],4)
        w=sorted(y for y,_ in s[:3]); y,e=s[3]
        ok+= slot(w,est(kind,p,y,e,rnd))==slot(w,y)
    return round(100*ok/N)
if __name__=='__main__':
    rows=[('epoca',0,'sa solo l epoca'),('abs',200,'±200 anni'),('abs',100,'±100'),('abs',50,'±50'),('abs',25,'±25'),('abs',10,'±10'),('rel',.3,'errore 30% della distanza da oggi'),('rel',.15,'15%'),('rel',.07,'7%')]
    print('giocatore | attuale | fatto dalla stessa epoca di una carta | finestra e fatto tutti della stessa epoca')
    for k,p,n in rows: print(n,'|',hit('attuale',k,p),'|',hit('epoca_carta',k,p),'|',hit('stessa',k,p))
