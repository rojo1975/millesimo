# Chi sceglie l'epoca nella regola a capitoli (D27, D32). Uso: python simulazione_lettore.py
# Mazzo base, capitoli da 3 turni, epoche non ripetute, pareggio risolto con l'anno scritto.
# Modello: ogni giocatore ha un'epoca forte (errore 8% della distanza da oggi) e sbaglia del 18% nelle altre;
# il Lettore sceglie la sua epoca forte se è libera, altrimenti una a caso.
import sys, os, json, random, collections
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'generatore'))
import genera_carte as G
C = json.load(open(os.path.join(os.path.dirname(os.path.abspath(G.__file__)), 'prototipo_finestra.json'), encoding='utf-8'))['carte']
EP = collections.defaultdict(list)
for c in C: EP[c['epoca']].append(G.anno_numerico(c['opzioni']['ABCD'.index(c['corretta'])]))
ORD = list(EP)
slot = lambda w, y: sum(1 for a in w if y > a)

def partita(rnd, n, regola, tattico, forte_err, L=3, goal=None):
    goal = goal or (7 if n < 5 else 6)
    forte = [rnd.choice(ORD) for _ in range(n)]
    stima = lambda i, y, e: y + rnd.uniform(-1, 1) * max(1.5, (2026 - y) * (forte_err if e == forte[i] else .18))
    pile = {e: rnd.sample(v, len(v)) for e, v in EP.items()}
    monete, usate, t, scelte, letto = [0] * n, [], 0, [0] * n, set()
    while True:
        cap = t // L
        lettore = cap % n if regola == 'fisso' else t % n          # 'ruota' e 'dado': il Lettore cambia a ogni turno
        letto.add(lettore)
        if t % L == 0:
            if len(usate) == 6: usate = []
            libere = [e for e in ORD if e not in usate]
            e = rnd.choice(libere) if regola == 'dado' or forte[lettore] not in libere else forte[lettore]
            usate.append(e); scelte[lettore] += 1
            win = sorted(pile[e].pop() for _ in range(3))
        y = pile[e].pop(); t += 1
        k = slot(win, y)
        ok = [i for i in range(n) if slot(win, stima(i, y, e)) == k]
        for i in ok: monete[i] += 2 if len(ok) == 1 else 1
        top = max(monete)
        if top >= goal:
            w = [i for i in range(n) if monete[i] == top]
            sp = len(w) > 1
            if sp:
                y = pile[e].pop(); w = [min(w, key=lambda i: abs(stima(i, y, e) - y))]
            return w[0], t, sp, scelte, len(letto)
        f = sorted(win + [y])
        if tattico and e == forte[lettore]:           # chi è forte stringe la finestra per rendere il turno difficile
            f = min((f[:j] + f[j+1:] for j in (0, 3)), key=lambda w: w[-1] - w[0])
        else: f.remove(rnd.choice(f))
        win = f

def riassunto(n, regola, L, goal, fe=.08, N=20000):
    rnd = random.Random(11); W = [0]*n; S = [0]*n; T = Z = Q = 0
    for _ in range(N):
        w, t, z, s, _l = partita(rnd, n, regola, False, fe, L, goal)
        W[w] += 1; T += t; Z += z; Q += sum(x > 0 for x in s)
        for i in range(n): S[i] += s[i]
    v = [round(100*x/N, 1) for x in W]
    return f"{n}g {regola} capitolo {L} vittoria a {goal} (forte {fe}) | vittorie {v} scarto {max(v)-min(v):.1f} | scelte {[round(x/N,2) for x in S]} | turni {T/N:.1f} | spareggi {100*Z/N:.0f}% | scelgono {Q/N:.1f}"

if __name__ == '__main__':
    print("== epoca a caso senza ripetizioni (carte epoca, D32)")
    for n in range(2, 7):
        print(riassunto(n, 'dado', 3, 7))
    print('== durata del capitolo e monete per vincere')
    for n in range(2, 7):
        for L in (2, 3):
            for goal in ((7,) if n < 5 else (6, 7, 8)):
                print(riassunto(n, 'fisso', L, goal))
    print('== epoca forte meno marcata (errore 14% invece di 18%)')
    for n, L, goal in ((2,3,7),(3,3,7),(4,2,7),(5,2,6),(5,2,7),(6,2,6),(6,2,7),(6,2,8)):
        print(riassunto(n, 'fisso', L, goal, .14))
    N = 20000
    for nome, tat, fe in (('scelta a caso della carta da togliere', False, .08), ('Lettore che stringe la finestra', True, .08), ('nessuna epoca forte', False, .18)):
        print('\n==', nome)
        for n in range(2, 7):
            for regola in ('ruota', 'fisso'):
                rnd = random.Random(11); W = [0]*n; S = [0]*n; T = Z = R = Q = 0
                for _ in range(N):
                    w, t, z, s, l = partita(rnd, n, regola, tat, fe)
                    W[w] += 1; T += t; Z += z; R += l; Q += sum(x > 0 for x in s)
                    for i in range(n): S[i] += s[i]
                v = [round(100*x/N, 1) for x in W]
                print(f"{n}g {regola:5} vittorie {v} scarto {max(v)-min(v):.1f} | scelte {[round(x/N,2) for x in S]} | turni {T/N:.1f} | spareggi {100*Z/N:.0f}% | scelgono {Q/N:.1f}, leggono {R/N:.1f}")
