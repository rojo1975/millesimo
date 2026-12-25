#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
MILLESIMO · Ogni anno al suo posto · materiali stampabili
==============================================

Produce, nella cartella indicata:
  plancia_A3.pdf            plancia (A3 orizzontale) con il promemoria del turno
  plancia_2xA4.pdf          la stessa plancia in due metà A4 da incollare
  tessere_monete.pdf        24 tessere A-D (fronte/retro) e 42 monete
  carte_epoca.pdf           6 carte epoca (fronte/retro), una per capitolo (D32)
  regolamento.pdf           il regolamento in una pagina A4

USO
    python materiali_finestra.py prototipo_finestra.json -o materiali
(il JSON serve solo per gli anni stampati sulle monete)
"""
import argparse
import json
import math
import os
import random

import genera_carte as g
from genera_carte import M, NAVY, IVORY, WHITE, GREY, GREY_L, EPOCHS, T, T_centro, rect, circle, line, icon, text_w, wrap
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor, Color

OCRA = HexColor('#D9A21B')
LINEN = HexColor('#EAE2D2')
ERE = list(EPOCHS.keys())


def nuova(path, w, h, titolo):
    c = canvas.Canvas(path, pagesize=(w * M, h * M))
    c.setTitle(titolo)
    c.setAuthor('Millesimo')
    c._pw, c._ph = w, h
    return c


def _punto(cx, cy, r, ang):
    """Punto sul cerchio: 0° = ore 12, senso orario (coordinate con y verso il basso)."""
    a = math.radians(ang - 90)
    return cx + r * math.cos(a), cy + r * math.sin(a)


def _arco(c, cx, cy, r, a0, a1, col, sw):
    c.setStrokeColor(col)
    c.setLineWidth(sw)
    c.setLineCap(0)
    p = c.beginPath()
    p.moveTo(*_punto(cx, cy, r, a0))
    for k in range(1, 41):
        p.lineTo(*_punto(cx, cy, r, a0 + (a1 - a0) * k / 40))
    c.drawPath(p, stroke=1, fill=0)


def logo(c, cx, cy, r, sw=None, scuro=False, piccolo=None):
    """Il segno (D30): l'anello delle sei epoche e, al centro, la Finestra.

    Versione normale (diametro da 10 mm in su): tre carte in fila e una carta
    ocra inclinata che scende nello spazio tra la seconda e la terza.
    Versione piccola (sotto i 10 mm): anello più spesso e quattro carte dritte,
    la terza ocra e un po' sollevata. `piccolo=None` sceglie da solo in base alla misura.
    """
    col = IVORY if scuro else NAVY
    if piccolo is None:
        piccolo = 2 * r < 10
    if piccolo:
        for i, k in enumerate(ERE):
            _arco(c, cx, cy, r * 0.86, i * 60 + 7, i * 60 + 53, EPOCHS[k]['color'], sw or r * 0.26)
        w, h, gap = r * 0.22, r * 0.46, r * 0.07
        for i in range(4):
            x = cx - (2 * w + 1.5 * gap) + i * (w + gap)
            y = cy - h / 2 + (-r * 0.08 if i == 2 else 0)
            rect(c, x, y, w, h, fill=OCRA if i == 2 else col, r=r * 0.04)
        return
    for i, k in enumerate(ERE):
        _arco(c, cx, cy, r * 0.9, i * 60 + 5, i * 60 + 55, EPOCHS[k]['color'], sw or r * 0.16)
    s = r * 1.3                       # scala del gruppo di carte
    w, h, gap = s * 0.20, s * 0.34, s * 0.16
    y0 = cy - r * 0.06 - h / 2 + s * 0.16
    xs = [cx - (1.5 * w + gap) + i * (w + gap) for i in range(3)]
    for x in xs:
        rect(c, x, y0, w, h, fill=col, r=s * 0.035)
    c.saveState()
    c.translate(xs[1] + w + gap / 2, y0 - h * 0.42)
    c.rotate(-14)
    rect(c, -w * 0.45, -h * 0.45, w * 0.9, h * 0.9, fill=OCRA, r=s * 0.03)
    c.restoreState()


def paragrafo(c, testo, x, y, w, font='Pop', size=8.2, col=NAVY, lead=1.42):
    l = size * lead / M
    for riga in wrap(testo, font, size, w):
        T(c, riga, x, y, font, size, col)
        y += l
    return y


# ------------------------------------------------------------------ plancia
PL_W, PL_H = 350.0, 128.0
SLOT_W, SLOT_H, ZONA = 66.0, 91.0, 34.0
LABEL = {'A': 'prima', 'B': 'tra', 'C': 'tra', 'D': 'dopo'}


def disegna_plancia(c, x0, y0):
    rect(c, x0, y0, PL_W, PL_H, fill=IVORY, stroke=NAVY, lw=0.5, r=6)
    rect(c, x0 + 2.5, y0 + 2.5, PL_W - 5, PL_H - 5, stroke=Color(0.086, 0.13, 0.23, alpha=0.35), lw=0.18, r=4.5)
    # intestazione
    logo(c, x0 + 16, y0 + 13, 5.2)
    T(c, 'Millesimo', x0 + 25, y0 + 16.2, 'Cardo', 17, NAVY)
    T(c, 'OGNI ANNO AL SUO POSTO', x0 + 25 + text_w('Millesimo', 'Cardo', 17) + 4, y0 + 15.6, 'Pop-Med', 6.4, GREY, sp=1.2)
    ax = x0 + PL_W - 16
    T(c, 'PIÙ ANTICO', ax - 92, y0 + 15.4, 'Pop-Med', 6.4, GREY, sp=1)
    T(c, 'PIÙ RECENTE', ax, y0 + 15.4, 'Pop-Med', 6.4, GREY, align='r', sp=1)
    xa1, xa2 = ax - 92 + text_w('PIÙ ANTICO', 'Pop-Med', 6.4, 1) + 3, ax - text_w('PIÙ RECENTE', 'Pop-Med', 6.4, 1) - 3
    line(c, xa1, y0 + 13.4, xa2, y0 + 13.4, GREY, 0.35)
    line(c, xa2 - 2.2, y0 + 12.0, xa2, y0 + 13.4, GREY, 0.35)
    line(c, xa2 - 2.2, y0 + 14.8, xa2, y0 + 13.4, GREY, 0.35)
    # zone e alloggiamenti
    x = x0 + 8
    ys = y0 + 24
    for i, L in enumerate('ABCD'):
        zc = x + ZONA / 2
        circle(c, zc, ys + SLOT_H / 2 - 4, 11, fill=NAVY)
        T_centro(c, L, zc, ys + SLOT_H / 2 - 4, 'Pop-Bold', 26, IVORY)
        T(c, LABEL[L].upper(), zc, ys + SLOT_H / 2 + 14, 'Pop-Med', 6.6, GREY, align='c', sp=1.2)
        x += ZONA
        if i < 3:
            c.setDash(2.2, 1.6)
            rect(c, x, ys, SLOT_W, SLOT_H, fill=WHITE, stroke=GREY_L, lw=0.35, r=3.5)
            c.setDash()
            c.setStrokeColor(LINEN)
            c.setLineWidth(0.6)
            c.circle(x + SLOT_W / 2, ys + SLOT_H / 2 - 4, 16, stroke=1, fill=0)
            T_centro(c, ['1ª carta', '2ª carta', '3ª carta'][i], x + SLOT_W / 2, ys + SLOT_H / 2 - 4, 'Cardo', 11,
                     GREY_L)
            T(c, 'LATO ANNO IN ALTO', x + SLOT_W / 2, ys + SLOT_H - 8, 'Pop', 5.2, GREY_L, align='c', sp=0.8)
            x += SLOT_W
    # fascia delle epoche
    bx, bw = x0 + 8, PL_W - 16
    seg = bw / 6
    for i, k in enumerate(ERE):
        rect(c, bx + i * seg + 0.4, y0 + PL_H - 7.5, seg - 0.8, 2.4, fill=EPOCHS[k]['color'], r=1.2)


def promemoria(c, x0, y0, w):
    T(c, 'UN TURNO IN QUATTRO PASSI', x0, y0, 'Pop-Med', 7.2, GREY, sp=1.4)
    passi = [
        ('Leggi', 'Il Lettore prende un fatto dalla pila dell’epoca e lo legge. L’anno è sul retro: gioca anche lui.'),
        ('Scegli', 'In 10 secondi ognuno posa coperta una tessera A, B, C o D. Si girano tutte insieme.'),
        ('Gira', 'Si scopre l’anno. Chi ha indovinato prende 1 moneta; se è l’unico, ne prende 2.'),
        ('Sposta', 'La carta entra nella finestra. Il Lettore ne toglie una a scelta. Il ruolo passa a sinistra.'),
    ]
    cw = (w - 3 * 8) / 4
    for i, (tit, txt) in enumerate(passi):
        x = x0 + i * (cw + 8)
        circle(c, x + 5, y0 + 11, 5, fill=OCRA)
        T_centro(c, str(i + 1), x + 5, y0 + 11, 'Pop-Bold', 10, NAVY)
        T(c, tit, x + 13, y0 + 13.6, 'Cardo', 15, NAVY)
        paragrafo(c, txt, x, y0 + 24, cw, size=9.6)
    y = y0 + 50
    line(c, x0, y, x0 + w, y, LINEN, 0.4)
    T(c, 'Ogni 3 turni girate una nuova carta epoca e rifate la finestra.', x0, y + 8, 'Cardo', 12, NAVY)
    T(c, 'Vince chi arriva per primo a 7 monete.', x0 + w, y + 8, 'Cardo', 12, NAVY, align='r')
    T(c, 'Stesso anno di una carta della finestra: valgono entrambi gli spazi accanto.', x0, y + 15,
      'Pop', 7.6, GREY)


def plancia(out_dir):
    c = nuova(os.path.join(out_dir, 'plancia_A3.pdf'), 420, 297, 'Millesimo · Ogni anno al suo posto · plancia')
    g.begin_page(c)
    disegna_plancia(c, 35, 22)
    line(c, 20, 170, 400, 170, GREY_L, 0.15)
    T(c, 'ritagliate la plancia lungo il bordo; il promemoria qui sotto si può tenere a parte',
      210, 166, 'Pop', 6, GREY_L, align='c')
    promemoria(c, 35, 190, 350)
    g.end_page(c)
    c.save()

    # due metà A4 orizzontali, con linguetta di incollaggio
    c = nuova(os.path.join(out_dir, 'plancia_2xA4.pdf'), 297, 210, 'Millesimo · Ogni anno al suo posto · plancia in due A4')
    taglio = 8 + ZONA * 2 + SLOT_W * 1.5      # a metà della seconda carta
    for parte in (0, 1):
        g.begin_page(c)
        c.saveState()
        if parte == 0:
            ox = 297 - 10 - taglio - 8         # allinea il taglio a destra
            p = c.beginPath()
            p.rect(0, 0, ox + taglio + 8, 210)
        else:
            ox = 10 - taglio
            p = c.beginPath()
            p.rect(10, 0, 287, 210)
        c.clipPath(p, stroke=0, fill=0)
        disegna_plancia(c, ox, 40)
        c.restoreState()
        if parte == 0:
            xl = ox + taglio
            c.setDash(1.5, 1.5)
            line(c, xl, 34, xl, 40 + PL_H + 6, GREY, 0.3)
            c.setDash()
            T(c, 'LINGUETTA: INCOLLARE SOTTO LA METÀ DESTRA', xl + 4, 37, 'Pop', 5.2, GREY, sp=0.6)
            T(c, 'Millesimo · Ogni anno al suo posto · plancia, metà sinistra (1/2)', 10, 12, 'Pop', 6.5, GREY_L)
        else:
            T(c, 'Millesimo · Ogni anno al suo posto · plancia, metà destra (2/2) · il bordo sinistro combacia con la linea'
                 ' tratteggiata della metà sinistra', 10, 12, 'Pop', 6.5, GREY_L)
        g.end_page(c)
    c.save()


# ------------------------------------------------------------------ tessere e monete
TS, GAP = 28.0, 4.0


def tessere_monete(out_dir, anni):
    c = nuova(os.path.join(out_dir, 'tessere_monete.pdf'), 210, 297, 'Millesimo · Ogni anno al suo posto · tessere e monete')
    gx = (210 - (4 * TS + 3 * GAP)) / 2
    gy = 30
    for lato in ('fronte', 'retro'):
        g.begin_page(c)
        T(c, 'MILLESIMO · TESSERE A–D · %s' % lato.upper()
          + (' · stampate fronte/retro, ribaltamento sul lato lungo' if lato == 'retro' else
             ' · un colore e un simbolo per giocatore'), 12, 12, 'Pop', 5.6, GREY_L, sp=0.5)
        for r, k in enumerate(ERE):
            col = EPOCHS[k]['color']
            for j, L in enumerate('ABCD'):
                jj = j if lato == 'fronte' else 3 - j
                x, y = gx + jj * (TS + GAP), gy + r * (TS + GAP)
                if lato == 'fronte':
                    rect(c, x, y, TS, TS, fill=col, r=3.2)
                    rect(c, x + 1.6, y + 1.6, TS - 3.2, TS - 3.2, stroke=Color(1, 1, 1, alpha=0.55), lw=0.25, r=2.2)
                    T_centro(c, L, x + TS / 2, y + TS / 2, 'Pop-Bold', 38, WHITE)
                    icon(c, EPOCHS[k]['icon'], x + TS - 5.6, y + 5.6, 4.2, WHITE, lw=2.0)
                    T(c, LABEL[L].upper(), x + TS / 2, y + TS - 3.4, 'Pop-Med', 5, WHITE, align='c', sp=0.9)
                else:
                    rect(c, x, y, TS, TS, fill=NAVY, r=3.2)
                    logo(c, x + TS / 2, y + TS / 2, 6.6, scuro=True)
                    icon(c, EPOCHS[k]['icon'], x + TS - 5.4, y + TS - 5.4, 3.6, col, lw=2.0)
        # segni di taglio leggeri
        g.end_page(c)

    # monete
    g.begin_page(c)
    T(c, 'MILLESIMO · 42 MONETE · solo fronte, su cartoncino 250–300 g/m² · ritagliate lungo il bordo', 12, 12,
      'Pop', 5.6, GREY_L, sp=0.5)
    R, passo = 11.0, 25.0
    cols, rows = 7, 6
    mx = (210 - (cols - 1) * passo) / 2
    my = 40
    for i in range(cols * rows):
        cx = mx + (i % cols) * passo
        cy = my + (i // cols) * passo
        anno = anni[i % len(anni)]
        c.setFillColor(OCRA)
        c.setStrokeColor(HexColor('#A87A0E'))
        c.setLineWidth(0.4)
        c.circle(cx, cy, R, stroke=1, fill=1)
        c.setStrokeColor(NAVY)
        c.setLineWidth(0.2)
        c.circle(cx, cy, R - 1.7, stroke=1, fill=0)
        c.setLineWidth(0.12)
        for k in range(60):
            a = math.radians(k * 6)
            c.line(cx + (R - 1.3) * math.cos(a), cy + (R - 1.3) * math.sin(a),
                   cx + (R - 0.4) * math.cos(a), cy + (R - 0.4) * math.sin(a))
        num, suf = g.split_year(anno)
        s = 12.0
        while text_w(num, 'Cardo', s) > 13.5:
            s -= 0.5
        T(c, num, cx, cy + 1.9, 'Cardo', s, NAVY, align='c')
        T(c, suf.upper() if suf else 'MILLESIMO', cx, cy + 5.6, 'Pop-Med', 3.6, NAVY, align='c', sp=0.5)
        circle(c, cx, cy - 5.2, 0.7, fill=NAVY)
    my2 = my + rows * passo + 8
    paragrafo(c, 'Ogni moneta vale 1. Su ognuna è coniato un anno del mazzo: il millesimo, appunto. '
                 'Per un’edizione speciale si possono usare monete di metallo.', 30, my2, 150, size=7.4,
              col=GREY)
    g.end_page(c)
    c.save()


# ------------------------------------------------------------------ carte epoca (D32)
# gli anni devono seguire epoca_da_anno() di genera_carte.py (D27)
ANNI_EPOCA = {'ANTICHITÀ': 'fino al 476', 'MEDIOEVO': '477 – 1452', 'ETÀ MODERNA': '1453 – 1799',
              'OTTOCENTO': '1800 – 1900', 'NOVECENTO': '1901 – 1969', 'DAL 1970': '1970 – oggi'}


def carta_epoca_fronte(c, k, x0, y0, edge):
    """Fronte: pannello del colore dell'epoca su bordo avorio (il taglio non tocca mai due colori diversi)."""
    e = EPOCHS[k]
    cx = x0 + g.CW / 2
    g._sfondo(c, x0, y0, edge, IVORY)
    rect(c, x0 + 3.2, y0 + 3.2, g.CW - 6.4, g.CH - 6.4, fill=e['color'], r=2.6)
    rect(c, x0 + 5, y0 + 5, g.CW - 10, g.CH - 10, stroke=Color(1, 1, 1, alpha=0.6), lw=0.25, r=1.6)
    T(c, 'CAPITOLO', cx, y0 + 13.4, 'Pop-Med', 6.4, IVORY, align='c', sp=1.6)
    icon(c, e['icon'], cx, y0 + 36, 30, WHITE, lw=1.6)
    s = 23.0
    while text_w(e['name'], 'Cardo', s) > g.CW - 16:
        s -= 0.5
    T(c, e['name'], cx, y0 + 64, 'Cardo', s, WHITE, align='c')
    T(c, ANNI_EPOCA[k], cx, y0 + 71.4, 'Pop-Med', 9.0, IVORY, align='c', sp=0.3)
    T(c, '3 carte nella finestra, poi 3 turni', cx, y0 + 79.2, 'Pop', 5.8, IVORY, align='c')


def carta_epoca_retro(c, x0, y0, edge):
    """Retro uguale per tutte: non deve far capire quale epoca c'è sotto."""
    cx = x0 + g.CW / 2
    g._sfondo(c, x0, y0, edge, NAVY)
    rect(c, x0 + 5, y0 + 5, g.CW - 10, g.CH - 10, stroke=Color(1, 1, 1, alpha=0.35), lw=0.25, r=1.6)
    logo(c, cx, y0 + 37, 14, scuro=True)
    T(c, 'Millesimo', cx, y0 + 64, 'Cardo', 20, IVORY, align='c')
    T(c, 'CARTA EPOCA', cx, y0 + 71, 'Pop-Med', 6.0, OCRA, align='c', sp=1.6)


def carte_epoca(out_dir):
    c = nuova(os.path.join(out_dir, 'carte_epoca.pdf'), 210, 297, 'Millesimo · Ogni anno al suo posto · carte epoca')
    gx, gy = (210 - 3 * g.CW) / 2, (297 - 3 * g.CH) / 2
    for lato in ('fronte', 'retro'):
        g.begin_page(c)
        for i, k in enumerate(ERE):
            col, row = i % 3 if lato == 'fronte' else 2 - i % 3, i // 3
            x, y, edge = gx + col * g.CW, gy + row * g.CH, (col == 0, row == 0, col == 2, row == 1)
            if lato == 'fronte':
                carta_epoca_fronte(c, k, x, y, edge)
            else:
                carta_epoca_retro(c, x, y, edge)
        g.crop_marks(c, gx, gy, 3, 2)
        T(c, 'MILLESIMO · CARTE EPOCA · %s · fronte/retro, ribaltamento sul lato lungo' % lato.upper(),
          10.5, 7.5, 'Pop', 5, GREY_L, sp=0.6)
        g.end_page(c)
    c.save()


# ------------------------------------------------------------------ regolamento
def regolamento(out_dir, n_carte=220):
    c = nuova(os.path.join(out_dir, 'regolamento.pdf'), 210, 297, 'Millesimo · Ogni anno al suo posto · regolamento')
    g.begin_page(c)
    X, W = 18.0, 174.0
    PS = 7.7                          # corpo del testo
    rect(c, 0, 0, 210, 38, fill=NAVY)
    logo(c, X + 11, 19, 9, scuro=True)
    T(c, 'Millesimo', X + 26, 22, 'Cardo', 30, IVORY)
    T(c, 'OGNI ANNO AL SUO POSTO', X + 27, 30, 'Pop-Med', 7.2, OCRA, sp=1.6)
    T(c, '2–6 giocatori · da 10 anni · 15 minuti', X + W, 15.5, 'Pop', 8.2, IVORY, align='r')
    T(c, 'Tre anni sul tavolo, un fatto da piazzare.', X + W, 23.5, 'Cardo', 11, IVORY, align='r')
    T(c, 'Tutti rispondono, nessuno deve sapere la data.', X + W, 29, 'Cardo', 11, IVORY, align='r')

    def titolo(s, y, x=X):
        T(c, s.upper(), x, y, 'Pop-Med', 7.4, HexColor('#B5532E'), sp=1.5)
        return y + 5.2

    # colonna sinistra e destra della parte alta
    y = titolo('Nella scatola', 48)
    y = paragrafo(c, f'{n_carte} carte fatto: davanti il fatto, dietro l’anno · 6 carte epoca · 1 plancia · '
                     '24 tessere A–D (4 a testa) · 42 monete. Per lo spareggio servono carta e penna.', X, y, 82, size=PS)
    y = titolo('Preparazione', y + 3)
    y = paragrafo(c, 'Dividete le carte fatto in sei pile, una per epoca (il simbolo è in alto a sinistra), '
                     'mescolatele e posatele con il fatto in alto. Mescolate coperte le 6 carte epoca. '
                     'Ognuno prende le 4 tessere del suo colore; le monete vanno al centro. Il più giovane '
                     'è il primo Lettore.', X, y, 82, size=PS)
    xd = X + 92
    y2 = titolo('Si gioca a capitoli', 48, xd)
    y2 = paragrafo(c, 'Ogni capitolo dura 3 turni e si gioca in una sola epoca. Girate una carta epoca. Prendete tre '
                     'carte da quella pila, giratele sul lato dell’anno e mettetele sulla plancia in ordine, dalla '
                     'più antica alla più recente: è la finestra. Dopo 3 turni rimettete tutte le carte usate in '
                     'fondo alla loro pila, con il fatto in alto, e girate la carta epoca successiva.', xd, y2, 82, size=PS)
    def schema(sx, sy, w):
        """La finestra dell'esempio: tre carte e i quattro spazi, centrati in una fascia larga w."""
        rc, wc, hc, sp = 3.8, 12.6, 25.0, 1.2
        zx = sx + (w - (8 * rc + 3 * wc + 6 * sp)) / 2
        cy = sy + hc / 2
        col = EPOCHS['NOVECENTO']['color']
        for i, L in enumerate('ABCD'):
            circle(c, zx + rc, cy, rc, fill=NAVY)
            T_centro(c, L, zx + rc, cy, 'Pop-Bold', 8.4, IVORY)
            zx += 2 * rc + sp
            if i < 3:
                rect(c, zx, sy, wc, hc, fill=col, r=1.5)
                rect(c, zx + 0.9, sy + 0.9, wc - 1.8, hc - 1.8, fill=WHITE, r=1.2)
                c.setStrokeColor(col)
                c.setLineWidth(0.3)
                c.setFillColor(IVORY)
                c.circle(zx + wc / 2, cy, 4.9, stroke=1, fill=1)
                T_centro(c, ('1912', '1945', '1961')[i], zx + wc / 2, cy, 'Cardo', 7.2, NAVY)
                zx += wc + sp

    # il turno
    y = max(y, y2) + 5
    line(c, X, y - 4, X + W, y - 4, LINEN, 0.4)
    y = titolo('Un turno in quattro passi', y + 1)
    passi = [
        ('Leggi', 'Il Lettore prende la prima carta dalla pila dell’epoca e legge il fatto, senza girarla. '
                  'Gioca anche lui: l’anno è sul retro e non lo vede nessuno.'),
        ('Scegli', 'Entro 10 secondi ognuno posa coperta una tessera: A prima della prima carta, B tra la prima '
                   'e la seconda, C tra la seconda e la terza, D dopo la terza. Poi si girano tutte insieme.'),
        ('Gira', 'Il Lettore gira la carta e legge anno e curiosità. Chi ha indovinato prende 1 moneta. '
                 'Se un solo giocatore ha indovinato, ne prende 2.'),
        ('Sposta', 'La carta entra nella finestra al suo posto: ora le carte sono quattro. Il Lettore ne toglie '
                   'una a scelta e la posa accanto alla carta epoca. Il ruolo di Lettore passa a sinistra.'),
    ]
    cw = (W - 8) / 2
    y0 = y + 2
    for i, (tit, txt) in enumerate(passi):
        x = X + (i % 2) * (cw + 8)
        yy = y0 + (i // 2) * 29
        circle(c, x + 4.2, yy + 3.6, 4.2, fill=OCRA)
        T_centro(c, str(i + 1), x + 4.2, yy + 3.6, 'Pop-Bold', 8.5, NAVY)
        T(c, tit, x + 11, yy + 5.6, 'Cardo', 13, NAVY)
        paragrafo(c, txt, x + 11, yy + 12, cw - 11)
    y = y0 + 59

    # esempio
    righe = [
        ('Capitolo', 'La carta epoca è il Novecento. Sul tavolo: 1912 (Titanic) · 1945 (Hiroshima) · 1961 (Gagarin).'),
        ('Si legge', '«Walt Disney crea Topolino».'),
        ('Si sceglie', 'Anna pensa che sia tra il Titanic e Hiroshima e posa B. Marco pensa che sia prima del Titanic '
                       'e posa A.'),
        ('Si gira', 'È il 1928, quindi lo spazio B. Solo Anna ha indovinato: prende 2 monete.'),
        ('Si sposta', 'Il 1928 va tra il 1912 e il 1945. Il Lettore toglie il 1961: '
                      'sul tavolo restano 1912, 1928, 1945.'),
    ]
    lead = PS * 1.42 / M
    WS = 82.0                         # fascia dello schema, a sinistra
    wt = W - WS - 24
    h = max(8 + sum(len(wrap(s, 'Pop', PS, wt)) * lead + 1.2 for _, s in righe), 46)
    rect(c, X, y, W, h, fill=IVORY, r=3)
    T(c, 'ESEMPIO', X + 6, y + 7, 'Pop-Med', 7, HexColor('#B5532E'), sp=1.5)
    schema(X, y + 12, WS)
    T(c, 'A prima · B e C in mezzo · D dopo', X + WS / 2, y + 42, 'Pop', 6.4, GREY, align='c')
    yy = y + 7
    for lab, txt in righe:
        T(c, lab, X + WS + 1, yy, 'Pop-Med', PS, NAVY)
        yy = paragrafo(c, txt, X + WS + 20, yy, wt, size=PS) + 1.2
    y += h + 7

    # fine e casi
    cw2 = (W - 8) / 2
    ya = titolo('Fine della partita', y)
    ya = paragrafo(c, 'Vince chi arriva per primo a 7 monete, anche a metà capitolo. Se ci arrivate in più nello '
                      'stesso turno vince chi ne ha di più.', X, ya, cw2, size=PS)
    ya = titolo('Spareggio', ya + 3)
    ya = paragrafo(c, 'Se siete ancora pari, si legge un altro fatto della stessa epoca e i giocatori pari scrivono '
                      'di nascosto l’anno: vince chi si avvicina di più. Se la distanza è uguale, un altro fatto.',
                   X, ya, cw2, size=PS)
    ya = titolo('Casi particolari', ya + 3)
    ya = paragrafo(c, 'Stesso anno di una carta della finestra: valgono entrambi gli spazi accanto. Nessuno '
                      'indovina: niente monete, la carta entra comunque. Finite le 6 carte epoca: rimescolatele.',
                   X, ya, cw2, size=PS)
    xb = X + cw2 + 8
    yb = titolo('Regola facile, per famiglie', y, xb)
    yb = paragrafo(c, 'Senza carte epoca e senza capitoli: mescolate tutte le carte fatto in un solo mazzo e fate la '
                      'finestra una volta sola, all’inizio. Le carte tolte si scartano. Il resto non cambia.', xb, yb, cw2, size=PS)
    yb = titolo('Per chi vuole di più: la Puntata', yb + 3, xb)
    yb = paragrafo(c, 'Prima che si girino le tessere puoi posare sulla tua 1 o 2 monete. Se indovini le '
                      'raddoppi, se sbagli vanno al centro.', xb, yb, cw2, size=PS)
    yb = titolo('Il consiglio per il Lettore', yb + 3, xb)
    yb = paragrafo(c, 'Togliere una carta vicina stringe la finestra e rende il turno difficile; toglierne una '
                      'lontana lo rende facile. Quando accanto alla carta epoca ci sono due carte tolte, il '
                      'prossimo è l’ultimo turno del capitolo.', xb, yb, cw2, size=PS)
    if max(ya, yb) > 287:
        print('ATTENZIONE: il testo del regolamento arriva a %.0f mm, troppo in basso' % max(ya, yb))
    T(c, 'Millesimo · Ogni anno al suo posto · prototipo per playtest · dicembre 2026', 105, 290, 'Pop', 6, GREY_L, align='c')
    g.end_page(c)
    c.save()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('json', help='mazzo (per gli anni delle monete)')
    ap.add_argument('-o', '--output', default='materiali')
    ap.add_argument('--fonts-dir', default='fonts')
    a = ap.parse_args()
    os.makedirs(a.output, exist_ok=True)
    g.prepara_font(a.fonts_dir)
    with open(a.json, encoding='utf-8') as f:
        d = json.load(f)
    carte = d['carte'] if isinstance(d, dict) else d
    anni = []
    for cd in carte:
        if 'opzioni' in cd and 'corretta' in cd:
            anni.append(cd['opzioni']['ABCD'.index(cd['corretta'])])
        elif 'anno' in cd:
            anni.append(str(cd['anno']))
    random.Random(1).shuffle(anni)
    plancia(a.output)
    tessere_monete(a.output, anni or ['1492'])
    carte_epoca(a.output)
    regolamento(a.output, len(carte))
    print('Fatto: plancia_A3.pdf, plancia_2xA4.pdf, tessere_monete.pdf, carte_epoca.pdf, regolamento.pdf in', a.output)


if __name__ == '__main__':
    main()
