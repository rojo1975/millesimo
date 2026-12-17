# -*- coding: utf-8 -*-
"""
Bilancia le lettere delle risposte giuste (A, B, C, D) nei file JSON delle carte.

Nella modalità «finestra» le lettere non si usano, ma nella vecchia modalità A-D una
distribuzione sbilanciata (per esempio B nel 40% dei casi) permette di indovinare
senza conoscere la risposta. Questo script porta ogni lettera al 25% (±1 carta).

Come funziona
  - Le carte che hanno già una lettera con posto libero restano come sono.
  - Le altre vengono spostate su una lettera sotto quota: le date sbagliate restano alla
    stessa distanza dall'anno giusto, ma alcune vengono specchiate prima o dopo (stessa
    funzione `ribilancia` di genera_carte.py), sempre in ordine crescente.
  - Se uno spostamento non è possibile (per esempio anni vicini al 2025) la carta resta com'è.
  - È ripetibile: su un file già bilanciato non cambia niente.

Uso
  python bilancia_lettere.py file.json [altro.json ...]            mostra la distribuzione
  python bilancia_lettere.py file.json --scrivi                    riscrive il file
  python bilancia_lettere.py file.json --scrivi --seme 7           altro rimescolamento

Da lanciare ogni volta che si aggiungono o si cambiano carte (vedi D18 nel registro delle decisioni).
Anche `genera_carte.py` avvisa se la distribuzione si discosta più di 5 punti dal 25%.
"""
import argparse
import collections
import json
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import genera_carte as g  # noqa: E402


def estrai(dati):
    return dati['carte'] if isinstance(dati, dict) else dati


def distribuzione(carte):
    c = collections.Counter(x['corretta'] for x in carte if 'opzioni' in x and 'corretta' in x)
    return {L: c.get(L, 0) for L in 'ABCD'}


def descrivi(d):
    n = sum(d.values()) or 1
    return '  '.join('%s %d (%.0f%%)' % (L, d[L], 100.0 * d[L] / n) for L in 'ABCD')


def bilancia(carte, seme=1):
    """Modifica le carte sul posto. Restituisce (carte spostate, carte non spostabili)."""
    rng = random.Random(seme)
    con = [c for c in carte if 'opzioni' in c and c.get('corretta') in tuple('ABCD')]
    n = len(con)
    quota = {L: n // 4 + (1 if i < n % 4 else 0) for i, L in enumerate('ABCD')}
    conta = collections.Counter()
    da_spostare = []
    for c in con:
        if conta[c['corretta']] < quota[c['corretta']]:
            conta[c['corretta']] += 1
        else:
            da_spostare.append(c)
    spostate, ferme = 0, []
    rng.shuffle(da_spostare)
    for c in da_spostare:
        opts = dict(zip('ABCD', c['opzioni']))
        libere = [L for L in 'ABCD' if conta[L] < quota[L]]
        rng.shuffle(libere)
        for L in libere:
            nuove, lett = g.ribilancia(opts, c['corretta'], random.Random(rng.random()), 'ABCD'.index(L))
            if lett == L:
                c['opzioni'] = [nuove[x] for x in 'ABCD']
                c['corretta'] = L
                conta[L] += 1
                spostate += 1
                break
        else:
            conta[c['corretta']] += 1
            ferme.append(c.get('numero', '?'))
    return spostate, ferme


def main():
    ap = argparse.ArgumentParser(description='Bilancia A-D delle risposte giuste nei JSON delle carte.')
    ap.add_argument('file', nargs='+')
    ap.add_argument('--scrivi', action='store_true', help='riscrive i file (senza: mostra soltanto)')
    ap.add_argument('--seme', type=int, default=1)
    a = ap.parse_args()
    for path in a.file:
        with open(path, encoding='utf-8') as f:
            dati = json.load(f)
        carte = estrai(dati)
        prima = distribuzione(carte)
        print('%s\n  prima: %s' % (path, descrivi(prima)))
        if not a.scrivi:
            continue
        spostate, ferme = bilancia(carte, a.seme)
        dopo = distribuzione(carte)
        print('  dopo:  %s  (spostate %d)' % (descrivi(dopo), spostate))
        if ferme:
            print('  non spostabili: %s' % ', '.join(str(x) for x in ferme))
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(dati, f, ensure_ascii=False, indent=2)
            f.write('\n')


if __name__ == '__main__':
    main()
