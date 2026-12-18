# Simulazione della regola a capitoli (D27). Uso: python simulazione_capitoli.py
from sim_base import *
def game(ps,rnd,var,L=3,goal=7):
    n=len(ps);coins=[0]*n;turns=0;ties=0
    piles={e:rnd.sample(v,len(v)) for e,v in EP.items()};order=list(EP);rnd.shuffle(order);ci=0
    allc=rnd.sample(cards,len(cards))
    def newwin():
        nonlocal ci
        e=order[ci%6];ci+=1;return e,sorted(piles[e].pop() for _ in range(3))
    if var=='stessa': e,win=newwin()
    else: win=sorted(y for y,_ in allc[:3]);allc=allc[3:]
    while True:
        if var=='stessa':
            if turns and turns%L==0: e,win=newwin()
            y=piles[e].pop()
        else: y,e=allc.pop()
        t=slot(win,y);turns+=1
        right=[i for i in range(n) if slot(win,est('rel',ps[i],y,e,rnd))==t]
        for i in right: coins[i]+=2 if len(right)==1 else 1
        f=sorted(win+[y]);f.remove(rnd.choice(f));win=f
        top=max(coins)
        if top>=goal:
            w=[i for i in range(n) if coins[i]==top]
            if len(w)==1: return w[0],turns,ties
            ties+=1
def stats(ps,var,G=3000):
    rnd=random.Random(5);W=collections.Counter();T=[];Z=0
    for _ in range(G):
        w,t,z=game(ps,rnd,var);W[w]+=1;T.append(t);Z+=z>0
    return [round(100*W[i]/G) for i in range(len(ps))],round(statistics.mean(T),1),round(100*Z/G)
for var in ('attuale','stessa'):
    print(var,'pari 15%',stats([.15]*4,var),'| misti 7/15/30/60%',stats([.07,.15,.3,.6],var))
