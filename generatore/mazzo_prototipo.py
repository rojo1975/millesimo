#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
MILLESIMO · La Finestra · scelta del mazzo prototipo
====================================================

Unisce i file JSON indicati, toglie i doppioni (stesso titolo), può escludere i temi
delicati e sceglie N carte per epoca, preferendo i livelli 1 e 2. Scrive un JSON
pronto per genera_carte.py, con le carte rinumerate da 1.

USO
    python mazzo_prototipo.py millesimo_bilanciato_*.json -o prototipo_finestra.json
    python mazzo_prototipo.py millesimo_bilanciato_*.json --per-epoca 20 --senza-delicate --seed 3
"""
import argparse
import json
import random
import sys

EPOCHE = ['Antichità', 'Medioevo', 'Età moderna', 'Ottocento', 'Novecento', 'Dal 2000']


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('json', nargs='+')
    ap.add_argument('-o', '--output', default='prototipo_finestra.json')
    ap.add_argument('--per-epoca', type=int, default=20)
    ap.add_argument('--senza-delicate', action='store_true')
    ap.add_argument('--seed', type=int, default=3)
    ap.add_argument('--solo-verificate', action='store_true',
                    help='solo carte con almeno una fonte con stato "verificata"')
    a = ap.parse_args()

    visti, carte = set(), []
    for path in a.json:
        with open(path, encoding='utf-8') as f:
            d = json.load(f)
        for c in (d['carte'] if isinstance(d, dict) else d):
            chiave = c['titolo'].strip().lower()
            if chiave in visti:
                continue
            visti.add(chiave)
            if a.senza_delicate and c.get('delicato'):
                continue
            if a.solo_verificate:
                f = c.get('fonte')
                elenco = f if isinstance(f, list) else [f] if f else []
                if not any(isinstance(x, dict) and x.get('stato') == 'verificata' for x in elenco):
                    continue
            carte.append(c)

    rng = random.Random(a.seed)
    scelte = []
    for ep in EPOCHE:
        gruppo = [c for c in carte if c.get('epoca') == ep]
        rng.shuffle(gruppo)
        gruppo.sort(key=lambda c: 0 if c.get('livello', 2) in (1, 2) else 1)
        if len(gruppo) < a.per_epoca:
            print('Attenzione: per %s ci sono solo %d carte' % (ep, len(gruppo)), file=sys.stderr)
        scelte += gruppo[:a.per_epoca]

    for i, c in enumerate(scelte, 1):
        c['numero'] = i
    with open(a.output, 'w', encoding='utf-8') as f:
        json.dump({'carte': scelte}, f, ensure_ascii=False, indent=1)
    print('Fatto: %d carte -> %s' % (len(scelte), a.output))


if __name__ == '__main__':
    main()
