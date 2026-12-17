#!/usr/bin/env python3
"""Simulazione di Millesimo - La Finestra.

Misura, su migliaia di partite, quanto è lontano l'anno del fatto letto dalla carta
più vicina della finestra (più è vicino, più il turno è difficile) e quanto spesso
la risposta giusta è A, B, C o D, con diverse regole per togliere la carta.

USO
    python strumenti/simulazione_finestra.py generatore
"""
import json,re,random,glob,statistics,sys
def num(s):
    s=str(s); bc='a.C' in s; n=int(re.findall(r'\d+',s)[0]); return -n if bc else n
years=[]
for f in sorted(glob.glob(sys.argv[1]+'/millesimo_bilanciato_*.json')):
    d=json.load(open(f)); c=d['carte'] if isinstance(d,dict) else d
    for x in c:
        y=num(x['opzioni']['ABCD'.index(x['corretta'])])
        years.append(y)
print('carte',len(years))
def width(win,y):
    # width of the gap that contains y (open-ended gaps: distance to nearest anchor)
    w=sorted(win)
    if y<w[0]: return w[0]-y, 'A'
    if y>w[-1]: return y-w[-1], 'D'
    for i in range(len(w)-1):
        if w[i]<=y<=w[i+1]: return w[i+1]-w[i], 'BC'[i] if i<2 else 'C'
def dist_nearest(win,y): return min(abs(y-a) for a in win)
def run(policy,rounds=12,games=4000):
    near=[];slots={'A':0,'B':0,'C':0,'D':0}
    for g in range(games):
        deck=years[:]; random.shuffle(deck)
        win=sorted(deck[:3]); deck=deck[3:]
        for r in range(rounds):
            y=deck.pop(); near.append(dist_nearest(win,y))
            _,s=width(win,y); slots[s]+=1
            four=sorted(win+[y])
            if policy=='random': four.remove(random.choice(four))
            elif policy=='tight':  # remove card that leaves the narrowest span
                best=min(four,key=lambda c:(lambda w:w[-1]-w[0])(sorted([z for z in four if z!=c])))
                four.remove(best)
            elif policy=='oldest_placed':
                four.remove(win[0]) if False else four.remove(random.choice([c for c in four if c!=y]))
            win=four
    near.sort(); n=len(near)
    q=lambda p: near[int(p*n)]
    tot=sum(slots.values())
    return dict(mediana=q(.5), p25=q(.25), p75=q(.75), sotto25anni=round(sum(1 for v in near if v<=25)/n*100), oltre300=round(sum(1 for v in near if v>300)/n*100), slot={k:round(v/tot*100) for k,v in slots.items()})
random.seed(7)
for p in ['random','tight']:
    print(p, run(p))
# baseline: simple "prima/dopo" vs previous card
d=[]
for g in range(4000):
    deck=years[:]; random.shuffle(deck)
    for i in range(12): d.append(abs(deck[i]-deck[i+1]))
d.sort(); print('prima/dopo vs carta precedente: mediana',d[len(d)//2],'% sotto 25 anni',round(sum(1 for v in d if v<=25)/len(d)*100),'% oltre 300', round(sum(1 for v in d if v>300)/len(d)*100))
