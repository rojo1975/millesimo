# -*- coding: utf-8 -*-
"""
Millesimo · gestione carte
App web locale per consultare, modificare e controllare i file JSON delle carte.

Avvio (dalla cartella principale del repository):
    pip install -r app/requirements.txt
    python app/app.py
poi apri http://127.0.0.1:5050 nel browser.

I file JSON restano la fonte dei dati: l'app li legge e li riscrive nello stesso formato
(indentazione 2, caratteri accentati in chiaro). Normalizzazione, fonti autorevoli,
bilanciamento delle lettere e PDF vengono da generatore/genera_carte.py e
generatore/bilancia_lettere.py, così app e generatore danno gli stessi risultati.
Vedi la decisione D19 in docs/decisioni.md.
"""
import collections
import datetime
import io
import json
import os
import re
import subprocess
import sys
import tempfile

from flask import Flask, jsonify, render_template, request, send_file

QUI = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(QUI)
GEN = os.path.join(REPO, 'generatore')
sys.path.insert(0, GEN)
import genera_carte as g  # noqa: E402
import bilancia_lettere as bl  # noqa: E402

app = Flask(__name__)
app.json.ensure_ascii = False
app.json.sort_keys = False

EPOCHE = ['Antichità', 'Medioevo', 'Età moderna', 'Ottocento', 'Novecento', 'Dal 1970']
CAMPI_FONTE = ('opera', 'voce', 'url', 'stato', 'verificata_il', 'nota')
ANNO_CORRENTE = datetime.date.today().year


# ------------------------------------------------------------------ file
def file_carte():
    """Elenco dei JSON di carte nella cartella generatore (esclude fonti e cache)."""
    out = []
    for nome in sorted(os.listdir(GEN)):
        if not nome.endswith('.json') or nome.startswith('verifica_cache') or nome == 'fonti_autorevoli.json':
            continue
        try:
            with open(os.path.join(GEN, nome), encoding='utf-8') as f:
                dati = json.load(f)
        except (OSError, ValueError):
            continue
        carte = dati.get('carte') if isinstance(dati, dict) else dati
        if isinstance(carte, list) and carte and isinstance(carte[0], dict) and 'titolo' in carte[0]:
            out.append(nome)
    return out


def percorso(nome):
    if nome not in file_carte():
        raise ValueError('file non valido: %s' % nome)
    return os.path.join(GEN, nome)


def leggi(nome):
    p = percorso(nome)
    with open(p, encoding='utf-8') as f:
        dati = json.load(f)
    carte = dati['carte'] if isinstance(dati, dict) else dati
    return dati, carte, os.path.getmtime(p)


def scrivi(nome, dati):
    p = percorso(nome)
    fd, tmp = tempfile.mkstemp(dir=GEN, suffix='.tmp')
    with os.fdopen(fd, 'w', encoding='utf-8') as f:
        json.dump(dati, f, ensure_ascii=False, indent=2)
        f.write('\n')
    os.replace(tmp, p)
    return os.path.getmtime(p)


# ------------------------------------------------------------------ controlli
def inizio_file(dati):
    return int(dati.get('numero_iniziale', 1)) if isinstance(dati, dict) else 1


def normalizza(raw, idx, inizio):
    """Carta normalizzata dal generatore, senza spostare la risposta giusta."""
    prima = g.RIBILANCIA[0]
    g.RIBILANCIA[0] = False
    try:
        return g.normalizza_carta(raw, idx, inizio, True), None
    except ValueError as e:
        return None, re.sub(r'^Carta \d+ \([^)]*\): ', '', str(e))
    finally:
        g.RIBILANCIA[0] = prima


def anno_giusto(raw):
    try:
        return str(raw['opzioni'][ord(str(raw['corretta']).upper()) - 65]).strip()
    except (KeyError, IndexError, TypeError):
        return str(raw.get('anno', '')).strip() or None


def problemi_carta(raw, norm, errore):
    """Controlli che riguardano solo questa carta: lista di (gravità, testo)."""
    p = []
    if errore:
        p.append(('errore', errore))
    ops = raw.get('opzioni')
    if isinstance(ops, list) and len(ops) == 4:
        nums = [g.anno_numerico(x) for x in ops]
        if None not in nums:
            if nums != sorted(nums):
                p.append(('avviso', 'opzioni non in ordine crescente'))
            if len(set(nums)) < 4:
                p.append(('errore', 'due opzioni con lo stesso anno'))
            futuri = [o for o, n in zip(ops, nums) if n > ANNO_CORRENTE]
            if futuri:
                p.append(('avviso', 'date nel futuro: %s' % ', '.join(futuri)))
    if norm and raw.get('epoca'):
        n_anno = g.anno_numerico(norm['year'] or '')
        if n_anno is not None and g.epoca_da_anno(n_anno) != norm['epoch']:
            p.append(('avviso', 'epoca «%s» ma l\'anno è «%s» (D23, D27)'
                      % (raw['epoca'], g.EPOCHS[g.epoca_da_anno(n_anno)]['name'])))
    if norm:
        stato = g.stato_fonte(norm)
        if stato == 'mancante':
            p.append(('avviso', 'senza fonte'))
        elif stato == 'proposta':
            p.append(('avviso', 'fonte solo proposta'))
        try:
            _l, _s, _ld, ok = g._fit_lines(g.titolo_breve(norm), 'Cardo', (9, 8.5, 8, 7.5, 7, 6.5, 6), 49, 3, None, 1.15)
            if not ok:
                p.append(('avviso', 'titolo lungo sul retro: aggiungi "breve"'))
        except Exception:  # noqa: font non disponibile
            pass
        if not str(raw.get('curiosita', '')).strip():
            p.append(('avviso', 'senza curiosità'))
    return p


def analizza(dati, carte):
    inizio = inizio_file(dati)
    righe, norm_list = [], []
    for i, raw in enumerate(carte):
        norm, err = normalizza(raw, i, inizio)
        norm_list.append(norm)
        righe.append(problemi_carta(raw, norm, err))
    # controlli sul mazzo: anni, titoli e numeri ripetuti
    anni = collections.defaultdict(list)
    titoli = collections.defaultdict(list)
    numeri = collections.defaultdict(list)
    for i, raw in enumerate(carte):
        a = anno_giusto(raw)
        if a:
            anni[a].append(i)
        titoli[str(raw.get('titolo', '')).strip().lower()].append(i)
        numeri[raw.get('numero')].append(i)
    for gruppo, testo in ((anni, 'stesso anno della carta'), (titoli, 'stesso titolo della carta'),
                          (numeri, 'stesso numero della carta')):
        for chiave, idx in gruppo.items():
            if len(idx) > 1 and chiave not in ('', None):
                for i in idx:
                    altri = ', '.join('#%s' % carte[j].get('numero', j + 1) for j in idx if j != i)
                    righe[i].append(('errore' if gruppo is not anni else 'avviso', '%s %s' % (testo, altri)))
    elenco = []
    for i, raw in enumerate(carte):
        norm = norm_list[i]
        elenco.append({
            'i': i,
            'numero': raw.get('numero'),
            'epoca': raw.get('epoca') or (g.epoca_da_anno(g.anno_numerico(anno_giusto(raw)) or 0).title()
                                          if anno_giusto(raw) else ''),
            'titolo': raw.get('titolo', ''),
            'anno': anno_giusto(raw),
            'livello': raw.get('livello'),
            'delicato': bool(raw.get('delicato')),
            'fonte': g.stato_fonte(norm) if norm else 'errore',
            'problemi': [{'gravita': a, 'testo': b} for a, b in righe[i]],
        })
    return elenco


def statistiche(carte, elenco):
    lett = collections.Counter(str(c.get('corretta', '')).upper() for c in carte if 'opzioni' in c)
    return {
        'totale': len(carte),
        'epoche': dict(collections.Counter(e['epoca'] for e in elenco)),
        'lettere': {L: lett.get(L, 0) for L in 'ABCD'},
        'livelli': dict(collections.Counter(str(e['livello']) for e in elenco)),
        'fonti': dict(collections.Counter(e['fonte'] for e in elenco)),
        'errori': sum(1 for e in elenco if any(p['gravita'] == 'errore' for p in e['problemi'])),
        'avvisi': sum(1 for e in elenco if any(p['gravita'] == 'avviso' for p in e['problemi'])),
    }


# ------------------------------------------------------------------ carta dal modulo
def carta_da_modulo(base, m):
    """Applica i campi del modulo alla carta originale, mantenendo ordine e campi sconosciuti."""
    c = dict(base)

    def metti(k, v):
        if v in (None, '', [], {}):
            c.pop(k, None)
        else:
            c[k] = v
    try:
        c['numero'] = int(m.get('numero'))
    except (TypeError, ValueError):
        pass
    metti('epoca', (m.get('epoca') or '').strip())
    c['titolo'] = (m.get('titolo') or '').strip()
    metti('breve', (m.get('breve') or '').strip())
    c['opzioni'] = [str(x).strip() for x in (m.get('opzioni') or ['', '', '', ''])][:4]
    c['corretta'] = (m.get('corretta') or 'A').upper()
    c['curiosita'] = (m.get('curiosita') or '').strip()
    liv = m.get('livello')
    metti('livello', int(liv) if str(liv) in ('1', '2', '3') else None)
    c['delicato'] = bool(m.get('delicato'))
    fonti = []
    for f in m.get('fonti') or []:
        d = {k: str(f.get(k, '')).strip() for k in CAMPI_FONTE}
        d = {k: v for k, v in d.items() if v}
        if d.get('opera') or d.get('url'):
            fonti.append(d)
    metti('fonte', fonti[0] if len(fonti) == 1 else fonti)
    return c


# ------------------------------------------------------------------ git
def git(*args):
    r = subprocess.run(['git'] + list(args), cwd=REPO, capture_output=True, text=True, encoding='utf-8')
    return r.returncode, (r.stdout + r.stderr).rstrip()   # rstrip: lo spazio iniziale di «git status --porcelain» conta


# ------------------------------------------------------------------ pagine e API
@app.get('/')
def pagina():
    return render_template('index.html', epoche=EPOCHE)


@app.get('/api/file')
def api_file():
    return jsonify(file=file_carte())


@app.get('/api/carte')
def api_carte():
    nome = request.args['f']
    dati, carte, mtime = leggi(nome)
    elenco = analizza(dati, carte)
    return jsonify(file=nome, mtime=mtime, carte=elenco, stat=statistiche(carte, elenco))


@app.get('/api/carta')
def api_carta():
    nome, i = request.args['f'], int(request.args['i'])
    _dati, carte, mtime = leggi(nome)
    raw = carte[i]
    fonti = raw.get('fonte') or []
    return jsonify(i=i, mtime=mtime, carta=raw, fonti=fonti if isinstance(fonti, list) else [fonti])


@app.post('/api/controlla')
def api_controlla():
    m = request.get_json()
    dati, carte, _mtime = leggi(m['file'])
    i = m.get('i')
    base = carte[i] if i is not None and 0 <= i < len(carte) else {}
    nuova = carta_da_modulo(base, m['carta'])
    prova = list(carte)
    if i is not None and 0 <= i < len(carte):
        prova[i] = nuova
    else:
        prova.append(nuova)
        i = len(prova) - 1
    el = analizza(dati, prova)[i]
    return jsonify(problemi=el['problemi'], fonte=el['fonte'])


@app.post('/api/salva')
def api_salva():
    m = request.get_json()
    nome = m['file']
    dati, carte, mtime = leggi(nome)
    if abs(mtime - float(m.get('mtime', 0))) > 1e-6:
        return jsonify(errore='Il file è cambiato fuori dall\'app dopo che l\'hai aperto: ricaricalo.'), 409
    i = m.get('i')
    nuova = carta_da_modulo(carte[i] if i is not None else {}, m['carta'])
    _n, err = normalizza(nuova, i or 0, inizio_file(dati))
    if err:
        return jsonify(errore='Non salvata: ' + err), 400
    if i is None:
        carte.append(nuova)
        i = len(carte) - 1
    else:
        carte[i] = nuova
    mtime = scrivi(nome, dati)
    return jsonify(ok=True, i=i, mtime=mtime)


@app.post('/api/elimina')
def api_elimina():
    m = request.get_json()
    dati, carte, mtime = leggi(m['file'])
    if abs(mtime - float(m.get('mtime', 0))) > 1e-6:
        return jsonify(errore='Il file è cambiato fuori dall\'app: ricaricalo.'), 409
    carte.pop(int(m['i']))
    return jsonify(ok=True, mtime=scrivi(m['file'], dati))


@app.get('/api/nuova')
def api_nuova():
    _dati, carte, _m = leggi(request.args['f'])
    n = max([c.get('numero', 0) for c in carte if isinstance(c.get('numero'), int)] or [0]) + 1
    # la lettera più rara, per non sbilanciare il mazzo
    lett = collections.Counter(str(c.get('corretta', '')).upper() for c in carte)
    corretta = min('ABCD', key=lambda L: lett.get(L, 0))
    return jsonify(carta={'numero': n, 'epoca': '', 'titolo': '', 'opzioni': ['', '', '', ''],
                          'corretta': corretta, 'curiosita': '', 'livello': 2, 'delicato': False},
                   fonti=[])


@app.post('/api/bilancia')
def api_bilancia():
    m = request.get_json()
    dati, carte, mtime = leggi(m['file'])
    if abs(mtime - float(m.get('mtime', 0))) > 1e-6:
        return jsonify(errore='Il file è cambiato fuori dall\'app: ricaricalo.'), 409
    prima = bl.distribuzione(carte)
    spostate, ferme = bl.bilancia(carte, int(m.get('seme', 1)))
    mtime = scrivi(m['file'], dati) if spostate else mtime
    return jsonify(prima=prima, dopo=bl.distribuzione(carte), spostate=spostate, ferme=ferme, mtime=mtime)


@app.post('/api/anteprima')
def api_anteprima():
    m = request.get_json()
    dati, carte, _m = leggi(m['file'])
    i = m.get('i')
    raw = carta_da_modulo(carte[i] if i is not None else {}, m['carta'])
    norm, err = normalizza(raw, i or 0, inizio_file(dati))
    if err:
        return jsonify(errore=err), 400
    modo = m.get('modo', 'finestra')
    if modo == 'classico' and not norm['opts']:
        return jsonify(errore='la carta non ha 4 opzioni'), 400
    fd, tmp = tempfile.mkstemp(suffix='.pdf')
    os.close(fd)
    try:
        g.costruisci_pdf([norm], tmp, modo)
        with open(tmp, 'rb') as f:
            pdf = f.read()
    finally:
        os.remove(tmp)
    return send_file(io.BytesIO(pdf), mimetype='application/pdf', download_name='anteprima.pdf')


@app.get('/api/git')
def api_git():
    _c, ramo = git('rev-parse', '--abbrev-ref', 'HEAD')
    _c, stato = git('status', '--porcelain')
    _c, ultimo = git('log', '-1', '--format=%h %s')
    return jsonify(ramo=ramo, modificati=[r for r in stato.splitlines() if r.strip()], ultimo=ultimo)


@app.post('/api/commit')
def api_commit():
    m = request.get_json()
    msg = (m.get('messaggio') or '').strip()
    if not msg:
        return jsonify(errore='scrivi il messaggio del commit'), 400
    file = [f for f in (m.get('file') or []) if f]
    if not file:
        return jsonify(errore='nessun file da includere'), 400
    log = []
    c, out = git('add', '--', *file)
    log.append(out)
    if c:
        return jsonify(errore=out), 500
    c, out = git('commit', '-m', msg, '--', *file)
    log.append(out)
    if c:
        return jsonify(errore=out or 'commit non riuscito'), 500
    if m.get('push'):
        c, out = git('push')
        log.append(out)
        if c:
            return jsonify(errore='Commit fatto, push non riuscito: ' + out, log=log), 500
    return jsonify(ok=True, log='\n'.join(x for x in log if x))


if __name__ == '__main__':
    g.carica_fonti_autorevoli()
    try:
        g.prepara_font(os.path.join(GEN, 'fonts'))
    except SystemExit as e:
        print('Font non disponibili, anteprima PDF disattivata:', e)
    porta = int(os.environ.get('PORTA', 5050))
    print('Millesimo · gestione carte → http://127.0.0.1:%d' % porta)
    app.run(host='127.0.0.1', port=porta, debug=False)
