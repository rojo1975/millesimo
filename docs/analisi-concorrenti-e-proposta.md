# Millesimo – analisi dei concorrenti e proposta di gioco

16 dicembre 2026 · Giovanni

## Sintesi

Millesimo ha un patrimonio raro (900 fatti datati e verificati, un'identità visiva solida, una pipeline JSON → PDF), ma il gioco attuale è un quiz a risposta multipla con 8 modalità e 600+ componenti: chi sa vince, chi non sa si annoia, e la scatola costa troppo.

La proposta è **Millesimo – La Finestra**: sul tavolo stanno sempre tre carte con l'anno scoperto, che creano quattro spazi A–D. Si legge un fatto e **tutti, contemporaneamente**, scelgono in quale spazio cade. Unisce le due leve che hanno fatto vendere milioni di copie ai concorrenti: non serve sapere l'anno esatto (Timeline, Hitster) e tutti giocano ogni carta (Wits & Wagers, Smart10). Nessun gioco di storia che ho trovato combina le due cose.

Una simulazione su 4.000 partite con i 900 anni reali del mazzo conferma che la difficoltà resta viva per tutta la partita e che le quattro risposte escono con uguale frequenza (25% ciascuna).

## Millesimo oggi: punti di forza e problemi

Il gioco attuale funziona così: un Lettore legge un fatto e quattro date A–D, tutti scelgono in segreto una tessera in 10 secondi, esatta = 3 punti, la più vicina = 1 punto; dopo 15 carte vince chi ha più punti. Attorno ci sono carte azione, scommessa, mazzo esperti, cooperativa, solitario, collezione e varianti.

**Cosa è già un vantaggio**

- **Il contenuto**: 900 fatti con anno, epoca, curiosità, livello 1–3 e flag «tema delicato», con fonti documentate. È l'asset più costoso da rifare ed è già pronto.
- **Tutti giocano ogni carta**: nessuna attesa del proprio turno.
- **L'identità**: il nome (l'anno su una moneta o su un'etichetta di vino) e il segno a sei archi + quattro punti sono ricercati e memorabili.
- **La produzione automatica**: genera\_carte.py produce carte stampabili con abbondanza e crocini, filtri per livello e temi delicati.

**Cosa frena il gioco**

| Problema | Perché pesa |
| --- | --- |
| È un quiz «o lo sai o no» | Con quattro date vicine (distanza mediana tra giusta e distrattore più vicino: 7–11 anni) vince quasi sempre chi conosce la storia; gli altri tirano a indovinare. |
| Risposte sbilanciate | In millesimo\_carte\_601\_900.json la giusta è la **B in 293 carte su 300**; nei bilanciati 301–600 è B in 126 e nei 601–900 in 220. Il generatore non rimescola le opzioni quando sono già nel JSON, quindi il difetto finisce in stampa: dopo pochi turni «sempre B» diventa una strategia. |
| Troppe modalità | 1 livello base + 8 moduli e varianti, due libretti, una sequenza di risoluzione in 6 passi. Il messaggio «semplice e veloce» si perde. |
| Troppi componenti | 600 carte, 18 carte azione, 24 tessere, 100 gettoni: costo alto e scatola grande, contro i 55–110 carte di una scatola Timeline. |
| Grafica «da scheda» | Fronte = testo + quattro pulsanti. È pulita ma non fa venire voglia di prendere la carta in mano. |
| Incoerenze | Età «da 8 anni» nella revisione grafica, «da 12 anni» su foglio base e scatola. |

## Concorrenti: vendite e perché funzionano

I giochi più venduti del genere hanno tutti regole spiegabili in un minuto e un meccanismo che fa giocare anche chi non è un esperto. I numeri sono quelli dichiarati dagli editori; per Timeline non ho trovato un totale ufficiale.

| Gioco (anno) | Vendite dichiarate | Come si gioca | Perché ha successo |
| --- | --- | --- | --- |
| [Hitster](https://www.toysnplaythings.media/jumbo-amplifies-hitster-sales-success-with-uk-pop-ups/) (2022, Jumbo) | oltre 8 milioni di unità (linea completa) | Scansioni il QR, l'app suona un brano, lo metti nella tua linea del tempo: prima, dopo o in mezzo ([regole](https://hitstergame.com/en-gb/?p=5312)) | Non serve l'anno esatto; la musica crea nostalgia e festa; gettoni per sfidare gli altri; edizioni per paese. |
| [Wits & Wagers](https://www.NorthStarGames.com/products/wits-wagers-deluxe-edition) (2005, North Star) | oltre 3 milioni | Tutti scrivono una stima numerica, poi scommettono sulla risposta più vicina, anche altrui | Si vince senza sapere: conta il fiuto e la scommessa; tutti rispondono a ogni domanda. |
| [Smart10](https://martinexshop.com/smart10-en) (Finlandia) | quasi 1 milione, 18 lingue, format TV | 10 risposte per carta; a turno rispondi o passi | Tutti coinvolti sempre; rischio «rispondo o mi fermo»; pacchetti di domande aggiuntivi. |
| [Timeline](https://www.zygomatic-games.com/game/timeline/) (2010–12, Asmodee/Zygomatic) | non dichiarato; decine di edizioni, Årets Spel 2012 | Metti una carta dalla tua mano nella linea comune, poi giri e controlli l'anno | Regole in un minuto; non serve l'anno, solo l'ordine; carte autocorrettive; scatola tascabile; molte espansioni. |
| [Anno Domini](https://www.meoplesmagazine.com/2014/05/18/anno-domini/) (1998, Abacus) | non dichiarato; circa 30 set | Si mettono in ordine eventi senza vedere le date; si può contestare la sequenza | Il bluff trasforma il quiz in un gioco sociale; set combinabili. |
| [Prima o Dopo](https://www.agi.it/cultura/news/2025-05-14/treccani-gioco-prima-dopo-secolo-31394737/) (2025, Treccani) | non dichiarato | 210 domande sull'anno di eventi 1925–2024, anche in versione digitale | Marchio autorevole, contenuto italiano, uso scolastico. È il concorrente italiano più diretto. |

**Cosa imparare**

1. **Non far dipendere tutto dal sapere.** Hitster e Timeline chiedono un ordine, non un numero; Wits & Wagers premia chi scommette bene.
2. **Nessuna attesa.** Smart10 e Wits & Wagers fanno rispondere tutti a ogni domanda.
3. **Un'emozione oltre alla nozione**: nostalgia (Hitster), bluff (Anno Domini), rischio (Smart10, Wits & Wagers).
4. **Scatola piccola e una linea di espansioni**: Timeline, Anno Domini e Smart10 vivono di set tematici.

Con Prima o Dopo, Treccani sta già sul terreno «indovina l'anno, contenuto italiano»: Millesimo deve distinguersi nel meccanismo, non solo nel tema.

## Le caratteristiche base

Queste dieci caratteristiche sono il metro con cui valutare ogni scelta di Millesimo. Lo stato attuale ne soddisfa quattro.

| # | Caratteristica | Obiettivo misurabile | Millesimo oggi |
| --- | --- | --- | --- |
| 1 | Si spiega in un minuto | Regole base su una facciata, 3 passi | In parte: il Livello 1 sì, il resto no |
| 2 | Non serve sapere l'anno esatto | Un principiante indovina almeno 1 volta su 3 | No |
| 3 | Tutti giocano ogni carta | Zero tempi morti | Sì |
| 4 | Turno breve | 30–45 secondi a carta | Sì |
| 5 | Partita breve | 15–20 minuti | In parte: 15–40 |
| 6 | Un momento di tensione a ogni carta | Rivelazione simultanea + scelta con rischio | In parte |
| 7 | Si impara qualcosa | Curiosità sul retro | Sì |
| 8 | Carte autocorrettive, niente carta e penna | Nessun componente da scrivere nel gioco base | Sì, tranne gli esperti |
| 9 | Scatola piccola, prezzo da regalo | 1 mazzo da 220–300 carte, 15–20 € | No: 600+ carte e 100 gettoni |
| 10 | Una linea espandibile | Set tematici combinabili | Possibile, non progettato |

## Proposta: Millesimo – La Finestra

Sul tavolo c'è sempre una «finestra» di tre carte con l'anno scoperto, in ordine cronologico. Tra e attorno a esse ci sono quattro spazi: **A** prima della prima, **B** tra la prima e la seconda, **C** tra la seconda e la terza, **D** dopo la terza. Ogni fatto letto va in uno di questi spazi, e tutti lo indovinano insieme.

**Componenti**

- 1 mazzo da 220–300 carte: fronte con il fatto (senza date), retro con l'anno grande e la curiosità.
- 1 plancia-regolo stretta con tre alloggiamenti per le carte e le lettere A–D stampate negli spazi.
- 1 set di tessere A–D per giocatore (fino a 6) e 40 monete.

**Preparazione**: girate tre carte sul lato dell'anno e mettetele in ordine sulla plancia. Il più giovane è il primo Lettore.

**Un turno in quattro passi**

1. **Leggi.** Il Lettore pesca e legge il fatto. Gioca anche lui: l'anno è sul retro.
2. **Scegli.** Entro 10 secondi tutti posano coperta la tessera A, B, C o D. Si rivela insieme.
3. **Gira.** Si scopre l'anno e si legge la curiosità. Chi ha indovinato prende 1 moneta; chi è l'**unico** ad aver indovinato ne prende 2. Se l'anno è uguale a quello di una carta della finestra, valgono entrambi gli spazi vicini.
4. **Sposta.** La nuova carta entra nella finestra al suo posto (ora sono quattro) e il Lettore ne toglie una a sua scelta. Il ruolo di Lettore passa a sinistra.

**Fine**: vince chi arriva per primo a 7 monete (6 con 5–6 giocatori). Una partita dura circa 12–15 turni, 15 minuti.

**Perché la scelta del Lettore conta**: togliendo una carta il Lettore stringe o allarga la finestra. Una finestra stretta sul Rinascimento è un regalo per chi lo conosce e una trappola per gli altri. È l'unica decisione strategica del gioco base, ed è facoltativa da pensare.

**Un solo modulo avanzato (nel retro del regolamento): la Puntata.** Prima di rivelare, si può mettere 1 o 2 monete proprie sulla tessera. Se hai ragione le raddoppi, se sbagli le perdi. Porta il «rischio» di Smart10 e Wits & Wagers senza nuovi componenti.

**Gioco in famiglia**: si usano solo carte di livello 1–2 senza il triangolo «!», come già previsto dal generatore.

**Le carte della finestra sono le carte del mazzo.** Ogni carta ha due facce: davanti il fatto, dietro titolo breve, anno e curiosità. All'inizio si girano tre carte dal mazzo; ogni carta letta, dopo la risposta, entra nella finestra sul lato dell'anno; quella tolta dal Lettore va negli scarti.

**Esempio.**

- **Sul tavolo**: 1492 (Colombo in America) · 1861 (Unità d'Italia) · 1969 (uomo sulla Luna).
- **Si legge**: «Scoppia la Prima guerra mondiale».
- **Si sceglie**: Anna pensa che sia prima dell'Unità d'Italia e posa B. Marco pensa che sia tra l'Unità e la Luna e posa C.
- **Si gira**: è il 1914, quindi lo spazio C. Solo Marco ha indovinato: prende 2 monete.
- **Si sposta**: il 1914 va tra il 1861 e il 1969. Il Lettore toglie il 1492: sul tavolo restano 1861, 1914, 1969.

**Prototipo pronto (dicembre 2026):** 120 carte (20 per epoca, livelli 1–2, senza temi delicati), plancia A3 o 2×A4, 24 tessere in sei colori, 42 monete con un anno coniato, regolamento in una pagina. Il generatore ha la nuova modalità «finestra» e ribilancia la posizione della risposta giusta nella modalità A–D: nel file 601–900 si passa da 293 «B» su 300 a 59/81/94/66.

## Perché è distintivo

La Finestra prende l'ordine relativo di Timeline e Hitster e il gioco simultaneo di Wits & Wagers e Smart10, e aggiunge una cosa che nessuno dei due ha: le opzioni non sono stampate sulla carta, le crea il tavolo, e cambiano a ogni turno.

|  | Timeline / Hitster | Wits & Wagers | Millesimo attuale | **Millesimo – La Finestra** |
| --- | --- | --- | --- | --- |
| Chi gioca ogni carta | Uno alla volta | Tutti | Tutti | **Tutti** |
| Cosa devi sapere | Prima o dopo | Un numero | L'anno tra 4 vicini | **Prima o dopo, tra 4 spazi** |
| Le opzioni | Crescono fino a 10+ spazi | Infinite | Fisse sulla carta | **Sempre 4, ma cambiano** |
| Decisione tattica | Gettoni di sfida | Scommessa | Carte azione (modulo) | **Il Lettore sceglie la finestra** |
| Componenti extra | App (Hitster) | Lavagnette, pennarelli | Tessere, gettoni, 600 carte | **Plancia-regolo, tessere, monete** |

In una riga per la scatola: *«Tre anni sul tavolo, un fatto da piazzare. Tutti rispondono, nessuno deve sapere la data.»*

**La simulazione**

Ho simulato 4.000 partite da 12 turni con i 900 anni reali dei file bilanciati, misurando la distanza tra l'anno del fatto e la carta più vicina della finestra: più è piccola, più il turno è difficile.

| Meccanica | Distanza mediana | Turni tesi (≤ 25 anni) | Turni banali (> 300 anni) |
| --- | --- | --- | --- |
| Prima/dopo rispetto alla carta precedente | 424 anni | 7% | 59% |
| **La Finestra (3 carte), carta tolta a caso** | **122 anni** | **18%** | **30%** |
| La Finestra, togliendo sempre la carta che stringe di più | 192 anni | 17% | 42% |

Tre conclusioni:

- Un semplice «prima o dopo» è banale in più di metà dei turni: la Finestra serve.
- Con la carta tolta a caso le quattro risposte escono il 25% delle volte ciascuna: niente «sempre B».
- Stringere sempre la finestra paradossalmente rende il gioco più facile, perché i fatti finiscono quasi sempre in A o D (81% dei casi). Se in playtest i Lettori tendono a farlo, la regola di riserva è «esce la carta entrata per prima», che nella simulazione dà gli stessi valori del caso.

## Grafica: la moneta e l'etichetta

Nella Finestra le carte passano la maggior parte del tempo **girate sul lato dell'anno**: il retro diventa la faccia che si vede di più e va progettato per primo. Il nome suggerisce già la direzione: il millesimo è l'anno coniato su una moneta e stampato sull'etichetta di un vino.

**Retro (lato anno): una moneta coniata.** L'anno grande in serif dentro un anello sottile nel colore dell'epoca, che riprende l'anello del logo. Sotto, la curiosità in piccolo. Tre carte in fila sulla plancia sembrano tre medaglie in una vetrina: è l'immagine da fotografare e mettere sulla scatola.

**Fronte (lato fatto): un'etichetta.** Fondo avorio, cornice sottile, il fatto in Cardo centrato come il nome di un vino, la fascia epoca con icona in alto. Niente più pulsanti A–D: il fronte respira.

**Illustrazioni, a costo controllato.** Disegnare 300 illustrazioni è il costo che Timeline sostiene e che qui non serve. Proposta: sei grandi incisioni al tratto, una per epoca (tempio, torre, bussola, ingranaggio, aereo, smartphone, già nei pittogrammi), monocrome nel colore dell'epoca; ogni carta ne mostra un ritaglio diverso dietro il testo, al 10–15% di opacità. Ogni carta sembra unica e la serie resta coerente.

**Monete.** Gettoni rotondi che sembrano conii, con un anno inciso diverso su ciascuno. Nell'edizione deluxe, monete di metallo: il pezzo che si tocca e si ricorda.

**Plancia-regolo.** Una striscia lunga e stretta come un righello antico, con le sei epoche in fascia colorata sul bordo e le lettere A–D grandi negli spazi tra gli alloggiamenti.

**Scatola.** Piccola e verticale come un astuccio di vino o un cofanetto da libreria: si vende bene in libreria, nei bookshop dei musei e come regalo, cioè dove non arriva lo scaffale «giochi».

Palette e font restano quelli dell'identità attuale (Inchiostro, Avorio, Ocra, sei colori d'epoca, Cardo e Poppins): funzionano già.

## Cosa tagliare, cosa riusare, prossimi passi

**Si riusa tutto il contenuto.** I 900 fatti con anno, epoca, curiosità, livello e flag delicato vanno bene così. Il generatore stampa già un fronte senza date («modalità esperti»): per La Finestra basta partire da lì. Le date distrattive non servono più nel gioco base.

**Si taglia dalla scatola base**: le carte azione, la cooperativa, la collezione, il solitario, il secondo mazzo, i 100 gettoni separati. Il solitario e la cooperativa si possono ripensare per La Finestra e pubblicare come regole gratuite via QR.

**Linea di espansioni** (stesse regole, mazzi da 110 carte combinabili): Italia, Scienza e invenzioni, Sicilia e Mediterraneo, Sport, Cinema e TV. Le edizioni locali sono un canale naturale per librerie e bookshop di musei.

**Prossimi passi**

- [ ] Correggere il bias delle risposte: rimescolare le opzioni in genera\_carte.py anche quando arrivano già nel JSON (serve se la versione A–D resta in vita, per esempio per la scuola).
- [ ] Stampare un prototipo della Finestra: 120 carte dal generatore in modalità esperti, una plancia A4, tessere esistenti.
- [ ] Playtest su 5 gruppi diversi (famiglia, appassionati, misto), misurando: secondi per turno, minuti per partita, % di turni in cui almeno uno indovina, chi vince (esperto o no), se i Lettori stringono la finestra.
- [ ] Decidere l'età in scatola: con l'ordine relativo 10+ è realistico.
- [ ] Verificare il marchio «Millesimo» per la classe 28 (giochi) su UIBM ed EUIPO.
- [ ] Disegnare due carte campione (fronte etichetta, retro moneta) e la plancia, prima di commissionare le incisioni.

## Fonti

Vendite e regole dei concorrenti dalle pagine collegate nella tabella dei concorrenti. Dati di Millesimo da regolamento, libretto, file JSON e script dell'archivio Millesimo (dicembre 2026); simulazione eseguita sui file millesimo\_bilanciato\_\*.json.
