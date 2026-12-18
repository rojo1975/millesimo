# Simulazione delle varianti con mazzo mescolato (D27). Uso: python simulazione_varianti.py
from sim_base import cards,EP,R,slot,est
import random,collections,statistics
def play(ps,rnd,var,goal=7,deck_src=cards):
    n=len(ps);coins=[0]*n;turns=0;ties=0;nocoin=0;draws=0
    deck=rnd.sample(deck_src,len(deck_src))
    win=sorted(deck[:3]);deck=deck[3:]  # (anno,epoca)
    while True:
        weps={e for _,e in win}
        if var=='pesca_stessa':   # pesca finché l'epoca coincide con una carta della finestra
            for i,(y,e) in enumerate(deck):
                if e in weps: break
            draws+=i+1; c=deck.pop(i)
        elif var=='sceglie3':     # il Lettore pesca 3 e legge quella di un'epoca presente nella finestra
            three=[deck.pop() for _ in range(3)];draws+=3
            good=[c for c in three if c[1] in weps]
            c=(good or three)[0]; three.remove(c); deck[:0]=three
        else: c=deck.pop();draws+=1
        y,e=c;t=slot([a for a,_ in win],y);turns+=1
        right=[i for i in range(n) if slot([a for a,_ in win],est('rel',ps[i],y,e,rnd))==t]
        if var=='tutti_zero' and len(right)==n: nocoin+=1
        else:
            for i in right: coins[i]+=2 if len(right)==1 else 1
        f=sorted(win+[c]);f.remove(rnd.choice(f));win=f
        if len(deck)<5: deck=rnd.sample(deck_src,len(deck_src))
        top=max(coins)
        if top>=goal:
            w=[i for i in range(n) if coins[i]==top]
            if len(w)==1: return w[0],turns,ties,draws/turns
            ties+=1
def stats(ps,var,goal=7,src=cards,G=3000):
    rnd=random.Random(3);W=collections.Counter();T=[];Z=0;D=[]
    for _ in range(G):
        w,t,z,d=play(ps,rnd,var,goal,src);W[w]+=1;T.append(t);Z+=z>0;D.append(d)
    return f"vittorie {[round(100*W[i]/G) for i in range(len(ps))]}, turni {statistics.mean(T):.1f}, pareggi {round(100*Z/G)}%, carte pescate/turno {statistics.mean(D):.1f}"
def hit(var,kind,p,src=cards,N=30000):
    rnd=random.Random(1);ok=0
    for _ in range(N):
        win=rnd.sample(src,3);weps={e for _,e in win};rest=[c for c in src if c not in win]
        if var=='pesca_stessa': c=rnd.choice([c for c in rest if c[1] in weps])
        elif var=='sceglie3':
            three=rnd.sample(rest,3);good=[c for c in three if c[1] in weps];c=(good or three)[0]
        else: c=rnd.choice(rest)
        w=sorted(a for a,_ in win);y,e=c
        ok+=slot(w,est(kind,p,y,e,rnd))==slot(w,y)
    return round(100*ok/N)
eq=[.15]*4;mx=[.07,.15,.3,.6]
print('RISPOSTE GIUSTE: epoca sola / ±100 / errore 15% / 30%')
for v in ('attuale','pesca_stessa','sceglie3'):
    print(v,[hit(v,'epoca',0),hit(v,'abs',100),hit(v,'rel',.15),hit(v,'rel',.3)])
late=[c for c in cards if c[0]>=1800]
print('mazzo solo 1800-2025 (',len(late),'carte)',[hit('attuale','abs',100,late),hit('attuale','abs',25,late),hit('attuale','rel',.15,late),hit('attuale','rel',.3,late)])
print('\nPARTITA, 4 giocatori: pari (15%) | misti 7/15/30/60%')
for v,g in (('attuale',7),('pesca_stessa',7),('sceglie3',7),('tutti_zero',7),('tutti_zero',5)):
    print(v,'meta',g,'|',stats(eq,v,g),'|',stats(mx,v,g))
print('solo 1800-2025 |',stats(eq,'attuale',7,late),'|',stats(mx,'attuale',7,late))
