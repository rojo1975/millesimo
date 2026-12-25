# Millesimo – Ogni anno al suo posto

Gioco di carte sulle date: si legge un fatto e si indovina dove cade nel tempo. La scatola base è dedicata alla storia.

Il sottotitolo non nomina la storia di proposito: lo stesso gioco funziona con qualsiasi cosa abbia una data, quindi le espansioni potranno cambiare tema (Cinema, Musica, Invenzioni, Sport, Italia…) mantenendo nome e sottotitolo. Gli anni sono confrontabili tra loro, perciò i mazzi si possono mescolare.

**Meccanica: la Finestra.** Sul tavolo ci sono sempre tre carte con l'anno scoperto, che creano quattro spazi A, B, C, D. Si legge un fatto e tutti, nello stesso momento, scelgono in quale spazio cade. Non serve sapere l'anno esatto, e nessuno aspetta il proprio turno.

> Tre anni sul tavolo, un fatto da piazzare. Tutti rispondono, nessuno deve sapere la data.

2–6 giocatori · da 10 anni · 15 minuti

## Contenuto del repository

| Cartella | Cosa contiene |
| --- | --- |
| `docs/` | Registro delle decisioni (`decisioni.md`), analisi dei concorrenti e proposta di gioco, regole |
| `generatore/` | Script Python che producono carte e materiali stampabili, i 900 fatti in JSON, le verifiche delle fonti, i font |
| `stampa/` | PDF pronti da stampare per il mazzo di prova |
| `originali/` | Materiali della prima versione (gioco a date A–D): regolamento, modalità aggiuntive, carte, scatola, identità visiva |
| `app/` | App web locale per gestire le carte nei JSON (avvio: `python app/app.py`, istruzioni in `app/LEGGIMI.md`) |
| `strumenti/` | Simulazioni: difficoltà della Finestra, varianti di regola, scelta dell'epoca |

## Come si gioca

Si gioca a capitoli di 3 turni, ognuno in una sola epoca: si gira una **carta epoca** e si prepara la finestra con tre carte di quell'epoca.

1. **Leggi.** Il Lettore prende un fatto dalla pila dell'epoca e lo legge. L'anno è sul retro: gioca anche lui.
2. **Scegli.** Entro 10 secondi ognuno posa coperta una tessera A, B, C o D. Si girano tutte insieme.
3. **Gira.** Si scopre l'anno. Chi ha indovinato prende 1 moneta; se è l'unico, ne prende 2.
4. **Sposta.** La carta entra nella finestra al suo posto. Il Lettore ne toglie una a scelta. Il ruolo passa a sinistra.

Vince chi arriva per primo a 7 monete; in caso di parità, chi scrive l'anno più vicino. Regole complete in [`docs/regole-la-finestra.md`](docs/regole-la-finestra.md).

## Stampare il prototipo

I PDF pronti sono in [`stampa/`](stampa/). Stampare al 100%, senza «adatta alla pagina»:

- `carte_finestra.pdf`: 220 carte, 50 pagine (25 fogli), fronte/retro, ribaltamento sul lato lungo, cartoncino 300 g/m²
- `plancia_A3.pdf` oppure `plancia_2xA4.pdf` (due metà da incollare)
- `tessere_monete.pdf`: pagine 1–2 fronte/retro, pagina 3 solo fronte
- `carte_epoca.pdf`: 6 carte epoca, fronte/retro, ribaltamento sul lato lungo, stesso cartoncino delle carte
- `regolamento.pdf`: una pagina A4
- `prova_stampa_logo.pdf`: il logo da 3 a 30 mm, per il controllo di stampa

Servono anche carta e penna per lo spareggio.

## Lettere delle risposte A–D

Le quattro lettere devono essere al 25% in ogni file di carte. Dopo aver aggiunto o cambiato carte:

```bash
cd generatore
python bilancia_lettere.py prototipo_finestra.json            # mostra la distribuzione
python bilancia_lettere.py prototipo_finestra.json --scrivi   # la riporta al 25%
```

## Rigenerare carte e materiali

Serve Python 3 con reportlab e fonttools (per centrare lettere e numeri nei cerchi).

```bash
cd generatore
pip install -r requirements.txt

# 1. il mazzo da 220 carte è già in prototipo_finestra.json (fonte verificata per ogni carta).
#    Un secondo mazzo autonomo da 220 carte, con fonti verificate, è in mazzo_storia_2.json (D24, D25).
#    Per estrarre un altro mazzo dai 900 fatti (non sovrascrivere prototipo_finestra.json):
# python mazzo_prototipo.py millesimo_bilanciato_1_300.json millesimo_bilanciato_301_600.json millesimo_bilanciato_601_900.json --senza-delicate -o mazzo_estratto.json

# 2. carte (modalità finestra, predefinita)
python genera_carte.py prototipo_finestra.json -o ../stampa/carte_finestra.pdf

# 3. plancia, tessere, monete, carte epoca, regolamento
python materiali_finestra.py prototipo_finestra.json -o ../stampa
```

Dettagli e opzioni in [`generatore/Uso.txt`](generatore/Uso.txt). Per un titolo troppo lungo sul retro della carta, aggiungere nel JSON il campo `"breve"`.

Ogni carta può riportare nel campo `fonte` da dove viene l'anno. Come «verificata» valgono solo fonti autorevoli e professionali, elencate in `generatore/fonti_autorevoli.json` (Wikipedia è esclusa). Il generatore conta le carte verificate; `--solo-verificate` stampa solo quelle.

La vecchia modalità a date A–D è ancora disponibile (`-m classico`). Ora sposta la risposta giusta in una posizione casuale mantenendo la difficoltà; per lasciare le date come nel JSON: `--senza-ribilancia`.

## Linea di prodotto

| Scatola | Contenuto |
| --- | --- |
| Millesimo · Storia | gioco base, fatti dall'antichità a oggi |
| Millesimo · Cinema, Musica, Invenzioni, Sport, Italia… | mazzi autonomi da 220 carte, stesse regole (D24) |

## Stato

- [x] Analisi dei concorrenti e scelta della variante
- [x] Nome e sottotitolo: Millesimo – Ogni anno al suo posto
- [x] Prototipo stampabile (220 carte, 6 carte epoca, plancia, tessere, monete, regolamento)
- [x] Correzione dello sbilanciamento delle risposte A–D nel generatore
- [ ] Playtest su 5 gruppi: secondi per turno, minuti per partita, chi vince, se il Lettore stringe troppo la finestra
- [x] Fonte autorevole verificata per ogni carta del mazzo da 220 (restano da verificare gli altri fatti dei tre file da 300)
- [ ] Decidere l'età in scatola
- [ ] Verificare il marchio «Millesimo» per giochi (classe 28) su UIBM ed EUIPO
- [ ] Carte campione definitive e illustrazioni (sei incisioni, una per epoca)

## Note sui dati

Epoche per anno: Antichità fino al 476, Medioevo 477–1452, Età moderna 1453–1799, Ottocento 1800–1900, Novecento 1901–1969, «Dal 1970» dal 1970 in poi (D23, confini aggiornati da D27). Se il JSON indica un'epoca diversa da quella dell'anno, generatore e app lo segnalano.

## Licenze

I font Cardo e Poppins sono distribuiti con licenza SIL Open Font License. Per il resto del materiale non è ancora stata scelta una licenza: finché non se ne aggiunge una, tutti i diritti sono riservati.
