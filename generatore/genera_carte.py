#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
MILLESIMO · generatore di carte da file JSON
=============================================

Legge un file JSON con i nuovi fatti storici e produce un PDF A4 pronto da
stampare: 9 carte per foglio (63 × 88 mm), fronte e retro, con abbondanza di
3 mm e segni di taglio. Grafica secondo l'identità visiva Millesimo
(font Cardo e Poppins, sei epoche, colori e pittogrammi). Tutto vettoriale.

USO
    pip install reportlab
    python genera_carte.py nuove_carte.json
    python genera_carte.py nuove_carte.json -o mie_carte.pdf --modalita classico

OPZIONI
    -o, --output        nome del PDF (default: <json>.pdf)
    -m, --modalita      finestra | classico | esperti | entrambi   (default: finestra)
                        finestra = Millesimo – Ogni anno al suo posto: fronte col solo fatto,
                        retro con titolo breve, anno coniato e curiosità
    --senza-ribilancia  classico: non spostare la risposta giusta (di default la posizione A-D
                        diventa casuale, mantenendo la distanza delle date sbagliate)
    --per-epoca N       al massimo N carte per epoca (prima livello 1, poi 2, poi 3)
    --solo-verificate   solo le carte con una fonte autorevole verificata
    --stampa-fonte      finestra: scrive in piccolo sul retro il nome della fonte verificata
    --fonti FILE        elenco delle fonti autorevoli (default: fonti_autorevoli.json)
    --inizio N          numero della prima carta se nel JSON non è indicato (default: 1)
    --seed N            seme per la posizione casuale della risposta giusta (default: 1)
    --fonts-dir DIR     cartella dei font Cardo/Poppins (default: ./fonts)
    --senza-abbondanza  niente abbondanza di 3 mm
    --no-auto-dc        non aggiungere «d.C.» agli anni dell'Antichità senza sigla
    --livelli 1,2       stampa solo le carte di quei livelli (le carte senza livello restano)
    --senza-delicate    esclude le carte con tema delicato (partita famiglia)

FORMATO DEL JSON
    Una lista di carte, oppure un oggetto {"numero_iniziale": 301, "carte": [...]}.

    Ogni carta può avere questi campi (in italiano):

    titolo      (obbligatorio) il fatto, es. "Cristoforo Colombo raggiunge le Americhe"
    curiosita   (consigliato)  il «Lo sapevi che…» del retro
    epoca       (facoltativo)  Antichità | Medioevo | Età moderna | Ottocento |
                               Novecento | Dal 2000.  Se manca, la ricavo dall'anno.
    numero      (facoltativo)  numero della carta; altrimenti progressivo
    livello     (facoltativo)  difficoltà 1-3: 1 = lo sanno quasi tutti, 2 = cultura
                               generale, 3 = per appassionati (tre puntini sulla carta)
    delicato    (facoltativo)  true se il tema è delicato per i bambini (stragi, terrorismo,
                               persecuzioni, bombe atomiche, esecuzioni e omicidi, epidemie,
                               grandi disastri): sulla carta compare il triangolo «!»
    breve       (facoltativo)  titolo corto per il retro della modalità finestra
    fonte       (consigliato)  da dove viene l'anno. Un oggetto, o una lista se sono più d'una:
                  "fonte": {
                    "opera": "Treccani – Dizionario di Storia",     nome della fonte
                    "voce": "Roma",                                  voce o capitolo
                    "url": "https://www.treccani.it/...",           link (se esiste)
                    "stato": "verificata",                           verificata | proposta
                    "verificata_il": "2026-12-17",                   data del controllo
                    "nota": "data tradizionale secondo Varrone"      facoltativa
                  }
                «verificata» = qualcuno ha aperto la fonte e conferma evento e anno.
                Vale solo per fonti autorevoli e professionali (enciclopedie professionali,
                istituzioni, musei, archivi, editori accademici) elencate in
                fonti_autorevoli.json; Wikipedia e siti amatoriali sono rifiutati.
                Una fonte verificata richiede "url" o "voce" e "verificata_il".
                «proposta» = trovata ma non ancora controllata.

    E poi UNA di queste tre forme per le risposte:

    1) opzioni + corretta
         "opzioni": ["1453", "1492", "1517", "1571"], "corretta": "B"
         ("corretta" può essere la lettera A-D, la posizione 1-4 oppure il testo)
    2) anno + errate   (le tre date sbagliate; la giusta va in posizione casuale)
         "anno": "1492", "errate": ["1453", "1517", "1571"]
    3) solo anno       (carta solo per la modalità esperti)
         "anno": "1492"

    Gli anni avanti Cristo si scrivono con la sigla: "776 a.C.". Gli anni senza
    sigla si intendono d.C.
"""
import argparse
import json
import math
import os
import random
import re
import sys
import unicodedata
import urllib.request

try:
    from reportlab.pdfgen import canvas
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    from reportlab.lib.colors import HexColor, Color
    from reportlab.lib.utils import simpleSplit
except ImportError:
    sys.exit("Manca reportlab: installalo con  pip install reportlab")

# ------------------------------------------------------------------ costanti
M = 72 / 25.4                    # punti per millimetro
CW, CH = 63.0, 88.0              # carta (mm)
BLEED = 3.0                      # abbondanza (mm)
NAVY = HexColor('#16213A')
IVORY = HexColor('#F4EEE2')
WHITE = HexColor('#FFFFFF')
GREY = HexColor('#6B7280')
GREY_L = HexColor('#9AA0AE')

EPOCHS = {
    'ANTICHITÀ': dict(name='Antichità', color=HexColor('#B5532E'), icon='tempio'),
    'MEDIOEVO': dict(name='Medioevo', color=HexColor('#6B4C9A'), icon='scudo'),
    'ETÀ MODERNA': dict(name='Età moderna', color=HexColor('#1F7A8C'), icon='bussola'),
    'OTTOCENTO': dict(name='Ottocento', color=HexColor('#4F7D3A'), icon='lampadina'),
    'NOVECENTO': dict(name='Novecento', color=HexColor('#2B5FA8'), icon='aereo'),
    'DAL 1970': dict(name='Dal 1970', color=HexColor('#C2185B'), icon='computer'),   # D28: monitor con piede
}

WARNINGS = []


def warn(msg):
    WARNINGS.append(msg)


# ------------------------------------------------------------------ font
FONT_FILES = {
    'Cardo': ('cardo', 'Cardo-Regular.ttf'),
    'Pop': ('poppins', 'Poppins-Regular.ttf'),
    'Pop-Med': ('poppins', 'Poppins-Medium.ttf'),
    'Pop-Bold': ('poppins', 'Poppins-Bold.ttf'),
}


def _cerca_font(nome_file, cartelle):
    nome = nome_file.lower()
    for base in cartelle:
        if not base or not os.path.isdir(base):
            continue
        for root, _dirs, files in os.walk(base):
            for f in files:
                if f.lower() == nome:
                    return os.path.join(root, f)
    return None


def prepara_font(fonts_dir):
    qui = os.path.dirname(os.path.abspath(__file__))
    cartelle = [fonts_dir, os.path.join(qui, 'fonts'), os.path.expanduser('~/.fonts'),
                os.path.expanduser('~/.local/share/fonts'), os.path.expanduser('~/Library/Fonts'),
                '/Library/Fonts', '/usr/share/fonts', '/usr/local/share/fonts',
                os.path.join(os.environ.get('WINDIR', 'C:\\Windows'), 'Fonts'),
                os.path.join(os.environ.get('LOCALAPPDATA', ''), 'Microsoft', 'Windows', 'Fonts')]
    for chiave, (cartella, nome_file) in FONT_FILES.items():
        percorso = _cerca_font(nome_file, cartelle)
        if not percorso:
            os.makedirs(fonts_dir, exist_ok=True)
            percorso = os.path.join(fonts_dir, nome_file)
            url = 'https://raw.githubusercontent.com/google/fonts/main/ofl/%s/%s' % (cartella, nome_file)
            print('Scarico il font %s …' % nome_file)
            try:
                urllib.request.urlretrieve(url, percorso)
            except Exception as e:  # noqa
                sys.exit("Impossibile trovare o scaricare %s (%s).\n"
                         "Scaricalo da Google Fonts (Cardo e Poppins, licenza OFL) e mettilo in %s"
                         % (nome_file, e, fonts_dir))
        pdfmetrics.registerFont(TTFont(chiave, percorso))


# ------------------------------------------------------------------ disegno: base (mm, y verso il basso)
def begin_page(c):
    c.saveState()
    c.translate(0, c._ph * M)
    c.scale(M, -M)


def end_page(c):
    c.restoreState()
    c.showPage()


def text_w(s, font, size, sp=0.0):
    return (pdfmetrics.stringWidth(s, font, size) + sp * max(len(s) - 1, 0)) / M


def T(c, s, x, y, font, size, color, align='l', sp=0.0, alpha=1.0):
    w = text_w(s, font, size, sp)
    if align == 'c':
        x -= w / 2
    elif align == 'r':
        x -= w
    c.saveState()
    c.translate(x, y)
    c.scale(1, -1)
    t = c.beginText(0, 0)
    t.setFont(font, size / M)
    t.setCharSpace(sp / M)
    t.setFillColor(color)
    if alpha < 1:
        c.setFillAlpha(alpha)
    t.textOut(s)
    c.drawText(t)
    c.restoreState()


_INCHIOSTRO = {}


def _limiti_glifi(font, s):
    """Limiti reali dell'inchiostro di una stringa, in unità del font: (sinistra, destra, basso, alto, unità per em)."""
    chiave = (font, s)
    if chiave in _INCHIOSTRO:
        return _INCHIOSTRO[chiave]
    try:
        from fontTools.ttLib import TTFont as _FT
        from fontTools.pens.boundsPen import BoundsPen
    except ImportError:
        # senza fontTools: larghezza tipografica e altezza delle maiuscole del font (meno preciso)
        face = pdfmetrics.getFont(font).face
        w = pdfmetrics.stringWidth(s, font, 1000)
        ris = (0, w, 0, getattr(face, 'capHeight', 700) or 700, 1000)
        _INCHIOSTRO[chiave] = ris
        return ris
    nome_file = pdfmetrics.getFont(font).face.filename
    ft = _INCHIOSTRO.get(('file', nome_file))
    if ft is None:
        ft = _FT(nome_file, lazy=True)
        _INCHIOSTRO[('file', nome_file)] = ft
    gs, cmap, hmtx = ft.getGlyphSet(), ft.getBestCmap(), ft['hmtx']
    x, sx, dx, bx, ax = 0, None, None, None, None
    for ch in s:
        nome = cmap.get(ord(ch))
        if nome is None:
            continue
        pen = BoundsPen(gs)
        gs[nome].draw(pen)
        if pen.bounds:
            x0, y0, x1, y1 = pen.bounds
            sx = x + x0 if sx is None else min(sx, x + x0)
            dx = x + x1 if dx is None else max(dx, x + x1)
            bx = y0 if bx is None else min(bx, y0)
            ax = y1 if ax is None else max(ax, y1)
        x += hmtx[nome][0]
    ris = (sx or 0, dx or x, bx or 0, ax or 0, ft['head'].unitsPerEm)
    _INCHIOSTRO[chiave] = ris
    return ris


def T_centro(c, s, cx, cy, font, size, color):
    """Scrive `s` con l'inchiostro centrato in orizzontale e in verticale sul punto (cx, cy).

    Serve per lettere e numeri dentro cerchi e tessere: usa i contorni reali dei glifi,
    non la larghezza tipografica né la linea di base."""
    sx, dx, bx, ax, em = _limiti_glifi(font, s)
    k = size / em / M                       # da unità del font a mm
    x = cx - (sx + dx) / 2 * k
    y = cy + (bx + ax) / 2 * k              # y verso il basso: la linea di base sta sotto il centro
    T(c, s, x, y, font, size, color)


def wrap(s, font, size, width_mm):
    return simpleSplit(s, font, size, width_mm * M)


def rect(c, x, y, w, h, fill=None, stroke=None, lw=0.2, r=0):
    if fill is not None:
        c.setFillColor(fill)
    if stroke is not None:
        c.setStrokeColor(stroke)
        c.setLineWidth(lw)
    s, f = (1 if stroke is not None else 0), (1 if fill is not None else 0)
    if r:
        c.roundRect(x, y, w, h, r, stroke=s, fill=f)
    else:
        c.rect(x, y, w, h, stroke=s, fill=f)


def circle(c, x, y, r, fill=None):
    c.setFillColor(fill)
    c.circle(x, y, r, stroke=0, fill=1)


def line(c, x1, y1, x2, y2, color, lw=0.2):
    c.setStrokeColor(color)
    c.setLineWidth(lw)
    c.setLineCap(0)
    c.line(x1, y1, x2, y2)


def polar(cx, cy, r, th):
    a = math.radians(th)
    return (cx + r * math.sin(a), cy - r * math.cos(a))


def crop_marks(c, gx, gy, nx, ny, off=4.0, ln=4.0):
    W, H = CW * nx, CH * ny
    for k in range(nx + 1):
        x = gx + k * CW
        line(c, x, gy - off - ln, x, gy - off, NAVY, 0.12)
        line(c, x, gy + H + off, x, gy + H + off + ln, NAVY, 0.12)
    for k in range(ny + 1):
        y = gy + k * CH
        line(c, gx - off - ln, y, gx - off, y, NAVY, 0.12)
        line(c, gx + W + off, y, gx + W + off + ln, y, NAVY, 0.12)


# ------------------------------------------------------------------ segni sulle carte: livello e tema delicato
DOTS_W = 2 * 0.95 + 2 * 2.7


def dots(c, x_right, y, level, fill_col, empty_col):
    for i in range(3):
        cx = x_right - 0.95 - (2 - i) * 2.7
        if i < level:
            circle(c, cx, y, 0.95, fill=fill_col)
        else:
            c.setStrokeColor(empty_col)
            c.setLineWidth(0.22)
            c.circle(cx, y, 0.95, stroke=1, fill=0)


def warn_icon(c, cx, cy, color):
    pts = [(cx, cy - 2.0), (cx + 2.3, cy + 1.8), (cx - 2.3, cy + 1.8)]
    p = c.beginPath()
    p.moveTo(*pts[0])
    p.lineTo(*pts[1])
    p.lineTo(*pts[2])
    p.close()
    c.setStrokeColor(color)
    c.setLineWidth(0.38)
    c.setLineJoin(1)
    c.drawPath(p, stroke=1, fill=0)
    line(c, cx, cy - 0.7, cx, cy + 0.45, color, 0.38)
    circle(c, cx, cy + 1.05, 0.26, fill=color)


# ------------------------------------------------------------------ pittogrammi delle epoche (griglia 24)
def _gear_pts():
    pts = []
    for i in range(8):
        a = i * 45
        for th, r in ((a - 15, 7.3), (a - 8.5, 10.0), (a + 8.5, 10.0), (a + 15, 7.3), (a + 22.5, 7.3)):
            pts.append(polar(12, 12, r, th))
    return pts


# Simboli delle epoche (D20): tempio, scudo, bussola, lampadina, aereo, smartphone.
# Torre e ingranaggio restano disponibili ma non sono più usati.
def icon(c, kind, cx, cy, s, color, lw=1.9):
    c.saveState()
    c.translate(cx, cy)
    c.scale(s / 24.0, s / 24.0)
    c.translate(-12, -12)
    c.setStrokeColor(color)
    c.setLineWidth(lw)
    c.setLineCap(1)
    c.setLineJoin(1)

    def P(ops, close=False):
        p = c.beginPath()
        for op in ops:
            if op[0] == 'M':
                p.moveTo(op[1], op[2])
            elif op[0] == 'L':
                p.lineTo(op[1], op[2])
            elif op[0] == 'C':
                p.curveTo(*op[1:])
        if close:
            p.close()
        c.drawPath(p, stroke=1, fill=0)

    if kind == 'tempio':
        P([('M', 3, 9.5), ('L', 12, 3.5), ('L', 21, 9.5)], close=True)
        for x in (6.5, 10.2, 13.8, 17.5):
            P([('M', x, 12.5), ('L', x, 19.5)])
        P([('M', 3.5, 19.5), ('L', 20.5, 19.5)])
    elif kind == 'torre':
        P([('M', 6, 20.5), ('L', 6, 4.5), ('L', 9.5, 4.5), ('L', 9.5, 7.5), ('L', 14.5, 7.5), ('L', 14.5, 4.5),
           ('L', 18, 4.5), ('L', 18, 20.5)])
        P([('M', 3.5, 20.5), ('L', 20.5, 20.5)])
        P([('M', 10, 20.5), ('L', 10, 16.8), ('C', 10, 13.6, 14, 13.6, 14, 16.8), ('L', 14, 20.5)])
    elif kind == 'bussola':
        c.circle(12, 12, 9.5, stroke=1, fill=0)
        P([('M', 12, 5.2), ('L', 13.8, 10.2), ('L', 18.8, 12), ('L', 13.8, 13.8), ('L', 12, 18.8), ('L', 10.2, 13.8),
           ('L', 5.2, 12), ('L', 10.2, 10.2)], close=True)
    elif kind == 'ingranaggio':
        pts = _gear_pts()
        P([('M',) + pts[0]] + [('L',) + q for q in pts[1:]], close=True)
        c.circle(12, 12, 3.2, stroke=1, fill=0)
    elif kind == 'aereo':
        P([('M', 12, 2.8), ('C', 13.2, 2.8, 13.8, 3.8, 13.8, 5.2), ('L', 13.8, 9.4), ('L', 21.5, 14), ('L', 21.5, 16.2),
           ('L', 13.8, 13.8), ('L', 13.8, 18.6), ('L', 16.3, 20.2), ('L', 16.3, 21.7), ('L', 12, 20.6), ('L', 7.7, 21.7),
           ('L', 7.7, 20.2), ('L', 10.2, 18.6), ('L', 10.2, 13.8), ('L', 2.5, 16.2), ('L', 2.5, 14), ('L', 10.2, 9.4),
           ('L', 10.2, 5.2), ('C', 10.2, 3.8, 10.8, 2.8, 12, 2.8)], close=True)
    elif kind == 'computer':          # D28: monitor con piede, simbolo di «Dal 1970»
        c.roundRect(3, 3.5, 18, 12.5, 1.8, stroke=1, fill=0)
        P([('M', 12, 16), ('L', 12, 19.2)])
        P([('M', 7.5, 20.2), ('L', 16.5, 20.2)])
    elif kind == 'smartphone':
        c.roundRect(7, 2.5, 10, 19, 2.6, stroke=1, fill=0)
        P([('M', 10.5, 5), ('L', 13.5, 5)])
        P([('M', 10.5, 19), ('L', 13.5, 19)])
    elif kind == 'scudo':
        P([('M', 12, 3), ('C', 9.5, 4.3, 7, 4.8, 5, 4.8), ('L', 5, 11), ('C', 5, 15.5, 8, 19, 12, 21),
           ('C', 16, 19, 19, 15.5, 19, 11), ('L', 19, 4.8), ('C', 17, 4.8, 14.5, 4.3, 12, 3)], close=True)
        P([('M', 12, 7), ('L', 12, 17)])
        P([('M', 8, 10.5), ('L', 16, 10.5)])
    elif kind == 'lampadina':
        P([('M', 9, 15.5), ('C', 9, 13.5, 6, 12, 6, 8.5), ('C', 6, 5.2, 8.7, 2.8, 12, 2.8),
           ('C', 15.3, 2.8, 18, 5.2, 18, 8.5), ('C', 18, 12, 15, 13.5, 15, 15.5)], close=True)
        for (x1, y, x2) in ((9.3, 17.5, 14.7), (9.8, 19.5, 14.2), (11, 21.3, 13)):
            P([('M', x1, y), ('L', x2, y)])
        P([('M', 10, 11), ('L', 11, 9), ('L', 12, 11), ('L', 13, 9), ('L', 14, 11)])
    c.restoreState()


def epoch_badge(c, key, cx, cy, d):
    e = EPOCHS[key]
    circle(c, cx, cy, d / 2, fill=e['color'])
    icon(c, e['icon'], cx, cy, d * 0.62, WHITE, lw=1.9)


# ------------------------------------------------------------------ carta: fronte e retro
def _sfondo(c, x0, y0, edge, fill):
    L, Tp, R, B = edge
    b = BLEED_ACTIVE[0]
    rect(c, x0 - (b if L else 0), y0 - (b if Tp else 0),
         CW + (b if L else 0) + (b if R else 0), CH + (b if Tp else 0) + (b if B else 0), fill=fill)


BLEED_ACTIVE = [BLEED]


def _alpha(col, a):
    return Color(col.red, col.green, col.blue, alpha=a)


def _fit_lines(text, font, sizes, width, max_lines, max_h=None, lead_k=1.2):
    for size in sizes:
        lines = wrap(text, font, size, width)
        lead = size * lead_k / M
        if len(lines) <= max_lines and (max_h is None or len(lines) * lead <= max_h):
            return lines, size, lead, True
    return lines, size, lead, False


def titolo_breve(card):
    """Titolo per il retro: campo «breve» del JSON oppure il titolo senza parentesi."""
    if card.get('short'):
        return card['short']
    t = re.sub(r'\s*\([^)]*\)', '', card['title']).strip()
    return t or card['title']


def draw_front_finestra(c, card, x0, y0, edge):
    """Fronte «etichetta»: solo il fatto, senza date, su avorio con filigrana dell'epoca."""
    e = EPOCHS[card['epoch']]
    col = e['color']
    L, Tp, R, B = edge
    b = BLEED_ACTIVE[0]
    _sfondo(c, x0, y0, edge, IVORY)
    rect(c, x0 - (b if L else 0), y0 - (b if Tp else 0),
         CW + (b if L else 0) + (b if R else 0), 10 + (b if Tp else 0), fill=col)
    icon(c, e['icon'], x0 + 7.0, y0 + 5.0, 5.4, WHITE, lw=2.0)
    T(c, e['name'].upper(), x0 + 12.2, y0 + 6.0, 'Pop-Med', 6.0, WHITE, sp=1.1)
    T(c, '#%d' % card['n'], x0 + CW - 5.0, y0 + 5.9, 'Pop', 5.8, WHITE, align='r', alpha=0.85)
    xr = x0 + CW - 5.0 - text_w('#%d' % card['n'], 'Pop', 5.8) - 3.4
    if card.get('level'):
        dots(c, xr, y0 + 5.0, card['level'], WHITE, WHITE)
        xr -= DOTS_W + 3.0
    if card.get('sens'):
        warn_icon(c, xr - 2.3, y0 + 5.0, WHITE)
    cx = x0 + CW / 2
    # cornice da etichetta: doppio filetto
    rect(c, x0 + 3.2, y0 + 13.2, CW - 6.4, CH - 16.4, stroke=col, lw=0.35, r=1.6)
    rect(c, x0 + 4.4, y0 + 14.4, CW - 8.8, CH - 18.8, stroke=_alpha(col, 0.45), lw=0.15, r=1.0)
    # filigrana: il pittogramma dell'epoca, grande e tenue
    icon(c, e['icon'], cx, y0 + 50, 44, _alpha(col, 0.09), lw=0.9)
    lines, size, lead, ok = _fit_lines(card['title'], 'Cardo', (16, 15, 14.5, 14, 13, 12, 11, 10), 46, 6, 46)
    if not ok:
        warn('Carta #%d: il titolo è molto lungo, rischia di non stare nello spazio.' % card['n'])
    tot = (len(lines) - 1) * lead
    yy = y0 + 49 - tot / 2 + size * 0.3 / M
    for ln in lines:
        T(c, ln, cx, yy, 'Cardo', size, NAVY, align='c')
        yy += lead
    line(c, cx - 6, y0 + 77.6, cx + 6, y0 + 77.6, col, 0.25)
    T(c, 'M I L L E S I M O', cx, y0 + 81.6, 'Pop-Med', 4.6, _alpha(NAVY, 0.55), align='c', sp=0.6)


def draw_back_finestra(c, card, x0, y0, edge):
    """Retro «moneta»: il lato che resta scoperto sul tavolo. Titolo breve, anno coniato, curiosità."""
    e = EPOCHS[card['epoch']]
    col = e['color']
    _sfondo(c, x0, y0, edge, col)
    rect(c, x0 + 3, y0 + 3, CW - 6, CH - 6, fill=WHITE, r=3.5)
    cx = x0 + CW / 2
    # titolo breve in alto
    lines, size, lead, ok = _fit_lines(titolo_breve(card), 'Cardo', (9, 8.5, 8, 7.5, 7, 6.5, 6), 49, 3, None, 1.15)
    if not ok:
        warn('Carta #%d: titolo lungo sul retro; aggiungi un campo "breve" nel JSON.' % card['n'])
    yy = y0 + 10.6
    for ln in lines:
        T(c, ln, cx, yy, 'Cardo', size, NAVY, align='c')
        yy += lead
    # la moneta
    cy, r_out = y0 + 40.5, 16.2
    c.setFillColor(IVORY)
    c.setStrokeColor(col)
    c.setLineWidth(0.55)
    c.circle(cx, cy, r_out, stroke=1, fill=1)
    c.setLineWidth(0.18)
    c.circle(cx, cy, r_out - 2.1, stroke=1, fill=0)
    c.setLineWidth(0.14)
    c.setLineCap(0)
    for k in range(72):  # zigrinatura
        a = math.radians(k * 5)
        c.line(cx + (r_out - 1.6) * math.cos(a), cy + (r_out - 1.6) * math.sin(a),
               cx + (r_out - 0.5) * math.cos(a), cy + (r_out - 0.5) * math.sin(a))
    icon(c, e['icon'], cx, cy - 8.4, 4.6, col, lw=1.8)
    num, suf = split_year(card['year'])
    size = 24.0
    while text_w(num, 'Cardo', size) > 23.5 and size > 12:
        size -= 0.5
    T(c, num, cx, cy + (3.2 if suf else 3.6), 'Cardo', size, NAVY, align='c')
    if suf:
        T(c, suf, cx, cy + 8.6, 'Cardo', 8.0, NAVY, align='c')
    # curiosità
    T(c, 'LO SAPEVI CHE…', cx, y0 + 61.8, 'Pop-Med', 4.6, col, align='c', sp=0.9)
    fact = card.get('fact') or ''
    flines, fsize, flead, ok = _fit_lines(fact, 'Pop', (6.0, 5.7, 5.4, 5.1, 4.8), 50, 4, None, 1.45) if fact \
        else ([], 6, 0, True)
    if not ok:
        warn('Carta #%d: la curiosità è molto lunga, rischia di non stare nello spazio.' % card['n'])
    yy = y0 + 66.2
    for ln in flines:
        T(c, ln, cx, yy, 'Pop', fsize, NAVY, align='c')
        yy += flead
    T(c, '#%d' % card['n'], cx, y0 + 82.4, 'Pop', 4.8, GREY_L, align='c')
    if STAMPA_FONTE[0]:
        ver = [f for f in card.get('fonti') or [] if f['stato'] == 'verificata']
        if ver:
            nome = ver[0]['opera'].split(' – ')[0].split(' - ')[0]
            T(c, 'Fonte: ' + nome, cx, y0 + 79.0, 'Pop', 4.2, GREY_L, align='c')
    if card.get('level'):
        dots(c, x0 + 9.5 + DOTS_W, y0 + 81.3, card['level'], col, HexColor('#C9C4B8'))
    if card.get('sens'):
        warn_icon(c, x0 + CW - 11.8, y0 + 81.3, col)


def draw_front(c, card, x0, y0, edge, mode):
    if mode == 'finestra':
        return draw_front_finestra(c, card, x0, y0, edge)
    e = EPOCHS[card['epoch']]
    col = e['color']
    L, Tp, R, B = edge
    b = BLEED_ACTIVE[0]
    _sfondo(c, x0, y0, edge, WHITE)
    rect(c, x0 - (b if L else 0), y0 - (b if Tp else 0),
         CW + (b if L else 0) + (b if R else 0), 11 + (b if Tp else 0), fill=col)
    icon(c, e['icon'], x0 + 7.2, y0 + 5.5, 5.8, WHITE, lw=2.0)
    T(c, e['name'].upper(), x0 + 12.6, y0 + 6.5, 'Pop-Med', 6.2, WHITE, sp=1.1)
    T(c, '#%d' % card['n'], x0 + CW - 5.0, y0 + 6.4, 'Pop', 6.0, WHITE, align='r', alpha=0.85)
    xr = x0 + CW - 5.0 - text_w('#%d' % card['n'], 'Pop', 6.0) - 3.6
    if card.get('level'):
        dots(c, xr, y0 + 5.5, card['level'], WHITE, HexColor('#FFFFFF'))
        xr -= DOTS_W + 3.2
    if card.get('sens'):
        warn_icon(c, xr - 2.3, y0 + 5.5, WHITE)
    cx = x0 + CW / 2

    if mode == 'classico':
        ok = False
        for size in (13.5, 13, 12.5, 12, 11.5, 11, 10.5, 10):
            lines = wrap(card['title'], 'Cardo', size, 50.5)
            lead = size * 1.2 / M
            if len(lines) <= 4 and len(lines) * lead <= 29:
                ok = True
                break
        if not ok:
            warn('Carta #%d: il titolo è molto lungo, rischia di non stare nello spazio.' % card['n'])
        tot = (len(lines) - 1) * lead
        yy = y0 + 28.8 - tot / 2 + size * 0.3 / M
        for ln in lines:
            T(c, ln, cx, yy, 'Cardo', size, NAVY, align='c')
            yy += lead
        T(c, 'IN CHE ANNO È SUCCESSO?', cx, y0 + 46.6, 'Pop', 4.7, GREY_L, align='c', sp=0.9)
        ph, gap = 7.0, 1.8
        top = y0 + CH - 5.5 - (4 * ph + 3 * gap)
        for i, L_ in enumerate('ABCD'):
            py = top + i * (ph + gap)
            rect(c, x0 + 5.5, py, CW - 11, ph, fill=IVORY, stroke=col, lw=0.3, r=2.4)
            circle(c, x0 + 5.5 + 3.8, py + ph / 2, 2.2, fill=col)
            T_centro(c, L_, x0 + 5.5 + 3.8, py + ph / 2, 'Pop-Bold', 6.0, WHITE)
            testo = card['opts'][L_]
            size_o = 9.0
            while text_w(testo, 'Pop-Med', size_o) > CW - 11 - 13 and size_o > 6:
                size_o -= 0.5
            T(c, testo, cx + 2.0, py + ph / 2 + 1.1 * size_o / 9.0, 'Pop-Med', size_o, NAVY, align='c')
    else:  # esperti: solo il fatto e uno spazio per la stima
        ok = False
        for size in (16, 15, 14.5, 14, 13, 12, 11, 10):
            lines = wrap(card['title'], 'Cardo', size, 50.5)
            lead = size * 1.2 / M
            if len(lines) <= 5 and len(lines) * lead <= 36:
                ok = True
                break
        if not ok:
            warn('Carta #%d: il titolo è molto lungo, rischia di non stare nello spazio.' % card['n'])
        tot = (len(lines) - 1) * lead
        yy = y0 + 33 - tot / 2 + size * 0.3 / M
        for ln in lines:
            T(c, ln, cx, yy, 'Cardo', size, NAVY, align='c')
            yy += lead
        T(c, 'IN CHE ANNO È SUCCESSO?', cx, y0 + 62.5, 'Pop', 4.7, GREY_L, align='c', sp=0.9)
        rect(c, x0 + 9, y0 + 66.5, CW - 18, 11, fill=IVORY, stroke=col, lw=0.3, r=2.4)
        line(c, x0 + 14, y0 + 74.5, x0 + CW - 14, y0 + 74.5, col, 0.25)
        T(c, 'scrivi la tua stima', cx, y0 + 71.0, 'Pop', 5.0, GREY_L, align='c')


def split_year(y):
    m = re.match(r'^(.*?)\s*(a\.C\.|d\.C\.)?$', y.strip())
    return m.group(1), (m.group(2) or '')


def draw_back(c, card, x0, y0, edge, mode):
    if mode == 'finestra':
        return draw_back_finestra(c, card, x0, y0, edge)
    e = EPOCHS[card['epoch']]
    col = e['color']
    _sfondo(c, x0, y0, edge, col)
    rect(c, x0 + 3, y0 + 3, CW - 6, CH - 6, fill=WHITE, r=3.5)
    cx = x0 + CW / 2
    epoch_badge(c, card['epoch'], cx, y0 + 14.5, 10.4)
    num, suf = split_year(card['year'])
    size, ssize = 27.0, 12.0
    gap = 1.3 if suf else 0
    wn = text_w(num, 'Cardo', size)
    ws = text_w(suf, 'Cardo', ssize) if suf else 0
    tot = wn + gap + ws
    if tot > 50:
        k = 50 / tot
        size, ssize, wn, ws, gap = size * k, ssize * k, wn * k, ws * k, gap * k
        tot = 50
    x = cx - tot / 2
    T(c, num, x, y0 + 34.2, 'Cardo', size, NAVY)
    if suf:
        T(c, suf, x + wn + gap, y0 + 34.2, 'Cardo', ssize, NAVY)
    T(c, 'RISPOSTA GIUSTA' if mode == 'classico' else 'ANNO ESATTO', cx, y0 + 39.6, 'Pop', 4.6, GREY, align='c', sp=0.9)
    if mode == 'classico' and card.get('letter'):
        circle(c, cx, y0 + 45.8, 2.9, fill=col)
        T_centro(c, card['letter'], cx, y0 + 45.8, 'Pop-Bold', 8.0, WHITE)
    line(c, cx - 22, y0 + 52.8, cx + 22, y0 + 52.8, col, 0.3)
    T(c, 'LO SAPEVI CHE…', cx, y0 + 57.6, 'Pop-Med', 4.8, col, align='c', sp=0.9)
    fact = card.get('fact') or ''
    ok = False
    for size in (6.5, 6.2, 5.9, 5.6):
        lines = wrap(fact, 'Pop', size, 46) if fact else []
        if len(lines) <= 5:
            ok = True
            break
    if not ok:
        warn('Carta #%d: la curiosità è molto lunga, rischia di non stare nello spazio.' % card['n'])
    lead = size * 1.5 / M
    yy = y0 + 62.4
    for ln in lines:
        T(c, ln, cx, yy, 'Pop', size, NAVY, align='c')
        yy += lead
    T(c, '#%d' % card['n'], cx, y0 + 81.4, 'Pop', 5.0, GREY_L, align='c')
    if card.get('level'):
        dots(c, x0 + 9.5 + DOTS_W, y0 + 80.2, card['level'], col, HexColor('#C9C4B8'))
    if card.get('sens'):
        warn_icon(c, x0 + CW - 11.8, y0 + 80.2, col)


# ------------------------------------------------------------------ lettura e controllo del JSON
def _senza_accenti(s):
    s = unicodedata.normalize('NFD', s)
    return ''.join(ch for ch in s if unicodedata.category(ch) != 'Mn').lower().strip()


EPOCA_ALIAS = {
    'antichita': 'ANTICHITÀ', 'medioevo': 'MEDIOEVO', 'eta moderna': 'ETÀ MODERNA',
    'ottocento': 'OTTOCENTO', 'novecento': 'NOVECENTO', 'dal 1970': 'DAL 1970',
    'dal 1970 a oggi': 'DAL 1970',
    # nome dell'ultima epoca prima di D27: le carte «Dal 2000» stanno tutte in «Dal 1970»
    'dal 2000': 'DAL 1970', 'dal 2000 a oggi': 'DAL 1970', '2000': 'DAL 1970',
}


def anno_numerico(s):
    """'776 a.C.' -> -776 ; '1492' -> 1492 ; altrimenti None"""
    m = re.match(r'^\s*(\d+)\s*(a\.?\s?C\.?|d\.?\s?C\.?)?\s*$', str(s), re.I)
    if not m:
        return None
    n = int(m.group(1))
    if m.group(2) and m.group(2).lower().startswith('a'):
        n = -n
    return n


def epoca_da_anno(n):
    if n <= 476:
        return 'ANTICHITÀ'
    if n < 1453:              # l'Età moderna comincia con la caduta di Costantinopoli (1453)
        return 'MEDIOEVO'
    if n < 1800:
        return 'ETÀ MODERNA'
    if n <= 1900:
        return 'OTTOCENTO'
    if n < 1970:              # D27: l'ultima epoca comincia nel 1970 (prima era «Dal 2000»)
        return 'NOVECENTO'
    return 'DAL 1970'


def normalizza_carta(raw, idx, inizio, auto_dc):
    errori = []
    etichetta = 'Carta %d' % (idx + 1)
    if not isinstance(raw, dict):
        raise ValueError('%s: deve essere un oggetto JSON.' % etichetta)
    titolo = str(raw.get('titolo', '')).strip()
    if not titolo:
        errori.append('manca "titolo"')
    opts, letter, anno = None, None, None
    if 'opzioni' in raw:
        o = raw['opzioni']
        if isinstance(o, dict):
            o = [o.get(L) for L in 'ABCD']
        if not isinstance(o, list) or len(o) != 4 or any(x in (None, '') for x in o):
            errori.append('"opzioni" deve contenere esattamente 4 valori')
        else:
            opts = {L: str(v).strip() for L, v in zip('ABCD', o)}
            c_ = raw.get('corretta')
            if c_ is None and 'anno' in raw:
                for L, v in opts.items():
                    if v == str(raw['anno']).strip():
                        letter = L
            elif isinstance(c_, int) and 1 <= c_ <= 4:
                letter = 'ABCD'[c_ - 1]
            elif isinstance(c_, str) and c_.strip().upper() in list('ABCD'):
                letter = c_.strip().upper()
            elif isinstance(c_, str) and c_.strip().isdigit() and 1 <= int(c_) <= 4:
                letter = 'ABCD'[int(c_) - 1]
            elif isinstance(c_, str):
                for L, v in opts.items():
                    if v == c_.strip():
                        letter = L
            if letter is None:
                errori.append('"corretta" mancante o non valida (usa A-D, 1-4 o il testo della risposta)')
            else:
                anno = opts[letter]
                if 'anno' in raw and str(raw['anno']).strip() != anno:
                    errori.append('"anno" (%s) non coincide con la risposta corretta (%s)' % (raw['anno'], anno))
    elif 'anno' in raw and 'errate' in raw:
        err = raw['errate']
        if not isinstance(err, list) or len(err) != 3:
            errori.append('"errate" deve contenere esattamente 3 date sbagliate')
        else:
            anno = str(raw['anno']).strip()
            rng = random.Random(RNG_SEED[0] * 100003 + idx)
            lista = [str(x).strip() for x in err]
            pos = rng.randrange(4)
            lista.insert(pos, anno)
            opts = dict(zip('ABCD', lista))
            letter = 'ABCD'[pos]
    elif 'anno' in raw:
        anno = str(raw['anno']).strip()   # solo esperti
    else:
        errori.append('servono "opzioni"+"corretta", oppure "anno"+"errate", oppure solo "anno"')

    epoca = None
    if raw.get('epoca'):
        epoca = EPOCA_ALIAS.get(_senza_accenti(str(raw['epoca'])))
        if not epoca:
            errori.append('epoca "%s" non riconosciuta (Antichità, Medioevo, Età moderna, Ottocento, Novecento, Dal 1970)'
                          % raw['epoca'])
    elif anno is not None:
        n = anno_numerico(anno)
        if n is None:
            errori.append('non riesco a ricavare l\'epoca dall\'anno "%s": indicala con "epoca"' % anno)
        else:
            epoca = epoca_da_anno(n)
    if epoca and anno is not None and raw.get('epoca'):
        n_anno = anno_numerico(anno)
        if n_anno is not None and epoca_da_anno(n_anno) != epoca:
            warn('%s (%s): epoca «%s» ma l\'anno %s è «%s» (regola delle epoche, D23 e D27)'
                 % (etichetta, titolo[:40], raw['epoca'], anno, EPOCHS[epoca_da_anno(n_anno)]['name']))
    livello = raw.get('livello')
    if livello is not None:
        if livello not in (1, 2, 3):
            errori.append('"livello" deve essere 1, 2 o 3')
            livello = None
    delicato = bool(raw.get('delicato', False))
    fonti = normalizza_fonte(raw.get('fonte'), errori)
    if errori:
        raise ValueError('%s (%s): %s.' % (etichetta, titolo[:40] or 'senza titolo', '; '.join(errori)))

    # «d.C.» esplicito nell'Antichità quando nessuna opzione ha la sigla a.C.
    if auto_dc and epoca == 'ANTICHITÀ':
        tutti = list(opts.values()) if opts else [anno]
        if not any('a.C' in t for t in tutti):
            def aggiungi(t):
                return t if 'd.C' in t else t + ' d.C.'
            if opts:
                opts = {k: aggiungi(v) for k, v in opts.items()}
            anno = aggiungi(anno)
    if opts and RIBILANCIA[0]:
        opts, letter = ribilancia(opts, letter, random.Random(RNG_SEED[0] * 7919 + idx))
    n = raw.get('numero', inizio + idx)
    return dict(n=int(n), epoch=epoca, title=titolo, opts=opts, letter=letter, year=anno,
                fact=str(raw.get('curiosita', '')).strip(), level=livello, sens=delicato,
                short=str(raw.get('breve', '')).strip(), fonti=fonti)


# ------------------------------------------------------------------ fonti
STATI_FONTE = ('verificata', 'proposta')


def normalizza_fonte(f, errori):
    """Legge il campo «fonte» (un oggetto, o una lista di oggetti se le fonti sono più d'una).
    Restituisce una lista di dizionari puliti, vuota se la carta non ha fonte."""
    if f in (None, '', [], {}):
        return []
    elenco = f if isinstance(f, list) else [f]
    out = []
    for i, x in enumerate(elenco, 1):
        dove = '"fonte"' if len(elenco) == 1 else '"fonte" n. %d' % i
        if not isinstance(x, dict):
            errori.append('%s deve essere un oggetto con "opera", "stato", ...' % dove)
            continue
        d = {k: str(x.get(k, '')).strip() for k in ('opera', 'voce', 'url', 'stato', 'verificata_il', 'nota')}
        if not d['opera']:
            errori.append('%s: manca "opera" (es. "Treccani – Dizionario di Storia")' % dove)
        if d['stato'] not in STATI_FONTE:
            errori.append('%s: "stato" deve essere "verificata" o "proposta"' % dove)
        if d['url'] and not re.match(r'^https?://\S+$', d['url']):
            errori.append('%s: "url" non valido' % dove)
        if d['stato'] == 'verificata':
            if not (d['url'] or d['voce']):
                errori.append('%s: una fonte verificata deve avere "url" oppure "voce"' % dove)
            if not re.match(r'^\d{4}-\d{2}-\d{2}$', d['verificata_il']):
                errori.append('%s: una fonte verificata deve avere "verificata_il" nel formato AAAA-MM-GG' % dove)
            motivo = fonte_non_autorevole(d)
            if motivo:
                errori.append('%s: "%s" non è tra le fonti autorevoli (%s); aggiungila a fonti_autorevoli.json '
                              'solo se è un\'enciclopedia professionale, un\'istituzione o un editore accademico'
                              % (dove, d['url'] or d['opera'], motivo))
        out.append(d)
    return out


FONTI_AUTOREVOLI = [None]
STAMPA_FONTE = [False]


def carica_fonti_autorevoli(path=None):
    path = path or os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonti_autorevoli.json')
    if not os.path.exists(path):
        FONTI_AUTOREVOLI[0] = {'domini': {}, 'opere_a_stampa': [], 'esclusi': {}}
        warn('Manca %s: nessuna fonte potrà risultare verificata.' % os.path.basename(path))
        return
    with open(path, encoding='utf-8') as f:
        FONTI_AUTOREVOLI[0] = json.load(f)


def _dominio(url):
    m = re.match(r'^https?://([^/:?#]+)', url.lower())
    return m.group(1) if m else ''


def fonte_non_autorevole(d):
    """None se la fonte è ammessa, altrimenti il motivo."""
    if FONTI_AUTOREVOLI[0] is None:
        carica_fonti_autorevoli()
    cfg = FONTI_AUTOREVOLI[0]
    if d['url']:
        host = _dominio(d['url'])
        for dom, perche in cfg.get('esclusi', {}).items():
            if host == dom or host.endswith('.' + dom):
                return perche
        for dom in cfg.get('domini', {}):
            if host == dom or host.endswith('.' + dom):
                return None
        return 'dominio %s non in elenco' % host
    opera = d['opera'].lower()
    if any(o.lower() in opera for o in cfg.get('opere_a_stampa', [])):
        return None
    return 'opera a stampa non in elenco'


def stato_fonte(card):
    if any(f['stato'] == 'verificata' for f in card.get('fonti') or []):
        return 'verificata'
    if card.get('fonti'):
        return 'proposta'
    return 'mancante'


def riepilogo_fonti(carte):
    conta = {'verificata': 0, 'proposta': 0, 'mancante': 0}
    for c in carte:
        conta[stato_fonte(c)] += 1
    return conta


# ------------------------------------------------------------------ ribilanciamento delle risposte A-D
RIBILANCIA = [True]
ANNO_MAX = 2025


def _astro(n):      # linea del tempo senza anno zero -> numeri consecutivi
    return n if n > 0 else n + 1


def _da_astro(a):
    return a if a > 0 else a - 1


def ribilancia(opts, letter, rng, posizione=None):
    """Sposta la risposta giusta in una posizione casuale (A-D) mantenendo la difficoltà:
    le date sbagliate restano alla stessa distanza dall'anno giusto, ma alcune vengono
    specchiate prima o dopo. Le date restano in ordine crescente sulla carta.
    Con `posizione` (0-3 = A-D) la risposta giusta va proprio in quella posizione; se non è
    possibile (per esempio oltre ANNO_MAX) restituisce le opzioni invariate."""
    anni = {L: anno_numerico(v) for L, v in opts.items()}
    if any(v is None for v in anni.values()):
        return opts, letter
    giusto = _astro(anni[letter])
    dist = [abs(_astro(anni[L]) - giusto) for L in 'ABCD' if L != letter]
    if 0 in dist:
        return opts, letter
    con_ac = any('a.C' in v for v in opts.values())
    con_dc = any('d.C' in v for v in opts.values())

    def fmt(n):
        if n < 0:
            return '%d a.C.' % -n
        if (con_ac or con_dc) and n <= 1000:
            return '%d d.C.' % n
        return str(n)

    posizioni = [0, 1, 2, 3]
    rng.shuffle(posizioni)
    if posizione is not None:
        posizioni = [posizione]
    for k in posizioni:              # k = quante date sbagliate stanno prima di quella giusta
        for tent in range(6 if posizione is None else 120):
            d = dist[:]
            if tent >= 60:        # posizione imposta e specchiatura impossibile (date a pari distanza,
                                  # oppure oltre ANNO_MAX): distanze ritoccate di poco
                d = [max(1, x + rng.randint(-max(1, x // 4), max(1, x // 4))) for x in d]
            rng.shuffle(d)
            nuovi = [giusto - x for x in d[:k]] + [giusto + x for x in d[k:]]
            if max(nuovi) <= ANNO_MAX and len(set(nuovi)) == 3 and giusto not in nuovi:
                break
        else:
            continue
        tutti = sorted(nuovi + [giusto])
        testi = [opts[letter] if a == giusto else fmt(_da_astro(a)) for a in tutti]
        return dict(zip('ABCD', testi)), 'ABCD'[tutti.index(giusto)]
    return opts, letter


def carica(path, inizio, auto_dc):
    with open(path, encoding='utf-8') as f:
        dati = json.load(f)
    if isinstance(dati, dict):
        inizio = int(dati.get('numero_iniziale', inizio))
        dati = dati.get('carte')
    if not isinstance(dati, list) or not dati:
        sys.exit('Il JSON deve essere una lista di carte (o {"carte": [...]}) e non può essere vuoto.')
    carte, problemi = [], []
    # lettere delle risposte giuste già bilanciate nel JSON (25% ±5 punti): le lascia come sono,
    # altrimenti avvisa e le sposta a caso (vedi bilancia_lettere.py per bilanciarle nel file)
    lett = [str(r.get('corretta', '')).strip().upper() for r in dati
            if isinstance(r, dict) and 'opzioni' in r]
    lett = [x for x in lett if x in ('A', 'B', 'C', 'D')]
    ribil_prima = RIBILANCIA[0]
    if lett:
        perc = {L: 100.0 * lett.count(L) / len(lett) for L in 'ABCD'}
        if max(abs(p - 25.0) for p in perc.values()) <= 5.0:
            RIBILANCIA[0] = False
        elif RIBILANCIA[0]:
            warn('Lettere delle risposte giuste sbilanciate (%s): le sposto a caso nel PDF; '
                 'per sistemarle nel JSON usa bilancia_lettere.py'
                 % ', '.join('%s %.0f%%' % (L, perc[L]) for L in 'ABCD'))
    for i, raw in enumerate(dati):
        try:
            carte.append(normalizza_carta(raw, i, inizio, auto_dc))
        except ValueError as e:
            problemi.append(str(e))
    RIBILANCIA[0] = ribil_prima
    if problemi:
        sys.exit('Ho trovato errori nel JSON:\n  - ' + '\n  - '.join(problemi))
    nums = [c['n'] for c in carte]
    doppi = sorted({n for n in nums if nums.count(n) > 1})
    if doppi:
        warn('Numeri carta ripetuti: %s' % ', '.join('#%d' % d for d in doppi))
    return carte


RNG_SEED = [1]


# ------------------------------------------------------------------ impaginazione
def costruisci_pdf(carte, out, modalita):
    c = canvas.Canvas(out, pagesize=(210 * M, 297 * M))
    c.setTitle('Millesimo · nuove carte')
    c.setAuthor('Millesimo')
    c._pw, c._ph = 210, 297
    gx, gy = (210 - 3 * CW) / 2, (297 - 3 * CH) / 2
    modi = ['classico', 'esperti'] if modalita == 'entrambi' else [modalita]
    for mode in modi:
        mazzo = carte
        if mode == 'classico':
            mancanti = [x['n'] for x in carte if not x['opts']]
            if mancanti:
                warn('Modalità classico: salto le carte senza 4 opzioni (%s).' % ', '.join('#%d' % n for n in mancanti))
            mazzo = [x for x in carte if x['opts']]
        for s in range(0, len(mazzo), 9):
            blocco = mazzo[s:s + 9]
            begin_page(c)
            for i, cd in enumerate(blocco):
                col, row = i % 3, i // 3
                draw_front(c, cd, gx + col * CW, gy + row * CH, (col == 0, row == 0, col == 2, row == 2), mode)
            for k in range(1, 3):
                line(c, gx + k * CW, gy, gx + k * CW, gy + 3 * CH, HexColor('#E3DED2'), 0.12)
                line(c, gx, gy + k * CH, gx + 3 * CW, gy + k * CH, HexColor('#E3DED2'), 0.12)
            crop_marks(c, gx, gy, 3, 3)
            T(c, 'MILLESIMO · %s · FRONTE' % mode.upper(), 10.5, 7.5, 'Pop', 5, GREY_L, sp=0.6)
            end_page(c)
            begin_page(c)
            for i, cd in enumerate(blocco):
                col, row = 2 - (i % 3), i // 3   # speculare: stampa fronte/retro sul lato lungo
                draw_back(c, cd, gx + col * CW, gy + row * CH, (col == 0, row == 0, col == 2, row == 2), mode)
            crop_marks(c, gx, gy, 3, 3)
            T(c, 'MILLESIMO · %s · RETRO · fronte/retro, ribaltamento sul lato lungo' % mode.upper(),
              10.5, 7.5, 'Pop', 5, GREY_L, sp=0.6)
            end_page(c)
    c.save()
    return len(modi)


def main():
    ap = argparse.ArgumentParser(description='Genera un PDF di carte Millesimo da un file JSON.')
    ap.add_argument('json', help='file JSON con i fatti')
    ap.add_argument('-o', '--output', help='PDF di uscita (default: nome del JSON + .pdf)')
    ap.add_argument('-m', '--modalita', choices=['finestra', 'classico', 'esperti', 'entrambi'], default='finestra',
                    help='finestra = Millesimo La Finestra (default); classico = date A-D; esperti = stima libera')
    ap.add_argument('--senza-ribilancia', action='store_true',
                    help='classico: lascia le date A-D come sono nel JSON (di default la risposta giusta '
                         'viene spostata in una posizione casuale)')
    ap.add_argument('--per-epoca', type=int,
                    help='prende al massimo N carte per epoca (prima livello 1, poi 2, poi 3)')
    ap.add_argument('--inizio', type=int, default=1, help='numero della prima carta (default 1)')
    ap.add_argument('--seed', type=int, default=1, help='seme per la posizione della risposta giusta')
    ap.add_argument('--fonts-dir', default='fonts', help='cartella dei font (default ./fonts)')
    ap.add_argument('--senza-abbondanza', action='store_true')
    ap.add_argument('--no-auto-dc', action='store_true')
    ap.add_argument('--livelli', help='solo questi livelli, es. 1,2')
    ap.add_argument('--senza-delicate', action='store_true', help='esclude le carte con tema delicato')
    ap.add_argument('--solo-verificate', action='store_true',
                    help='stampa solo le carte con una fonte autorevole verificata')
    ap.add_argument('--stampa-fonte', action='store_true',
                    help='finestra: scrive in piccolo sul retro il nome della fonte verificata')
    ap.add_argument('--fonti', help='elenco delle fonti autorevoli (default fonti_autorevoli.json '
                                    'accanto allo script)')
    a = ap.parse_args()

    RNG_SEED[0] = a.seed
    RIBILANCIA[0] = not a.senza_ribilancia
    if a.senza_abbondanza:
        BLEED_ACTIVE[0] = 0.0
    out = a.output or os.path.splitext(a.json)[0] + '.pdf'
    prepara_font(a.fonts_dir)
    carica_fonti_autorevoli(a.fonti)
    STAMPA_FONTE[0] = a.stampa_fonte
    carte = carica(a.json, a.inizio, not a.no_auto_dc)
    if a.livelli:
        try:
            ok = {int(x) for x in a.livelli.split(',')}
        except ValueError:
            sys.exit('--livelli vuole numeri separati da virgola, es. 1,2')
        carte = [x for x in carte if x['level'] is None or x['level'] in ok]
    if a.senza_delicate:
        carte = [x for x in carte if not x['sens']]
    if a.solo_verificate:
        carte = [x for x in carte if stato_fonte(x) == 'verificata']
    if a.per_epoca:
        scelte = []
        for ep in EPOCHS:
            gruppo = [x for x in carte if x['epoch'] == ep]
            gruppo.sort(key=lambda x: (x['level'] or 2))
            scelte += gruppo[:a.per_epoca]
        carte = scelte
    if not carte:
        sys.exit('Con questi filtri non resta nessuna carta.')
    costruisci_pdf(carte, out, a.modalita)
    for w in WARNINGS:
        print('ATTENZIONE:', w, file=sys.stderr)
    print('Fatto: %d carte -> %s' % (len(carte), out))
    r = riepilogo_fonti(carte)
    print('Fonti: %d verificate, %d solo proposte, %d senza fonte' % (r['verificata'], r['proposta'], r['mancante']))


if __name__ == '__main__':
    main()
