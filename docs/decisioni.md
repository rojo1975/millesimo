# Millesimo – Registro delle decisioni

Ogni scelta importante sul gioco, con il motivo e le alternative scartate. Il file si aggiorna a ogni modifica importante: le decisioni nuove vanno in fondo, quelle superate restano con la nota «superata da».

Ultimo aggiornamento: 25 dicembre 2026

---

## D1 · Meccanica: la Finestra al posto del quiz con quattro date

**Decisione.** Sul tavolo ci sono sempre tre carte con l'anno scoperto, che creano quattro spazi A–D. Si legge un fatto e tutti scelgono in quale spazio cade.

**Perché.**
- Nel quiz con quattro date vicine (distanza mediana 7–11 anni) vinceva quasi sempre chi conosceva la storia e gli altri tiravano a caso.
- I giochi di maggior successo del genere chiedono un ordine, non un numero (Timeline, Hitster), e fanno giocare tutti a ogni domanda (Wits & Wagers, Smart10). La Finestra unisce le due cose.
- Le opzioni non sono stampate sulla carta: le crea il tavolo e cambiano a ogni turno.

**Alternative scartate.**
- Quiz A–D attuale: troppo «o lo sai o no».
- «Prima o dopo» rispetto all'ultima carta: nella simulazione il 59% dei turni è banale (distanza oltre 300 anni).
- Scrivere l'anno su una lavagnetta, come in Wits & Wagers: servono pennarelli e il gioco rallenta.

**Dati.** Simulazione su 4.000 partite con i 900 anni reali del mazzo: con la Finestra la distanza mediana è di 122 anni, il 30% dei turni è facile, il 18% teso (entro 25 anni), e ogni lettera è giusta nel 25% dei casi. Script: `strumenti/simulazione_finestra.py`.

## D2 · Un solo mazzo, carte a due facce

**Decisione.** Le carte della finestra sono le stesse del mazzo. Davanti c'è il fatto senza date; dietro il titolo breve, l'anno e la curiosità.

**Perché.** Così servono meno componenti e non c'è un mazzo separato di «anni». Il titolo sul retro è indispensabile: sul tavolo si deve capire a quale evento corrisponde ogni anno, altrimenti non si può ragionare su «prima o dopo».

## D3 · Il turno in quattro passi

**Decisione.** Leggi, scegli (10 secondi, tessere coperte, rivelazione insieme), gira, sposta.

**Perché.** Il turno dura 30–45 secondi, nessuno aspetta e la rivelazione simultanea crea un momento di tensione a ogni carta. Il Lettore gioca anche lui, perché l'anno è sul retro.

## D4 · Punteggio e fine partita (6 monete in 5-6 giocatori e turno in più superati da D32)

**Decisione.** Chi indovina prende 1 moneta; se è l'unico, ne prende 2. Vince chi arriva per primo a 7 monete (6 con 5 o 6 giocatori). Se ci arrivano in più nello stesso turno vince chi ne ha di più; se c'è ancora parità si gioca un altro turno.

**Perché.**
- Il bonus «unico» premia chi sa quando gli altri sbagliano e rende interessanti i turni difficili.
- Una corsa a 7 monete chiude la partita in 12–15 turni, circa 15 minuti.
- Le monete richiamano il nome: il millesimo è l'anno coniato su una moneta.

**Alternativa scartata.** I punti 3/1 del vecchio gioco (esatta / più vicina): con la Finestra la risposta è giusta o sbagliata e non esiste una «più vicina».

## D5 · Il Lettore toglie una carta a scelta

**Decisione.** Dopo l'inserimento le carte sono quattro: il Lettore ne toglie una a sua scelta.

**Perché.** È l'unica decisione tattica del gioco: stringere la finestra rende il turno successivo difficile, allargarla lo rende facile. Il ruolo di Lettore gira, quindi la scelta tocca a tutti a turno.

**Rischio e regola di riserva.** Nella simulazione, stringere sempre la finestra rende paradossalmente il gioco più facile, perché i fatti finiscono quasi sempre in A o D (81% dei casi). Se nei playtest i Lettori lo fanno sempre, si passa alla regola «esce la carta che è nella finestra da più tempo», che nella simulazione dà gli stessi risultati della scelta casuale.

## D6 · Anno uguale a una carta della finestra

**Decisione.** Valgono entrambi gli spazi accanto a quella carta.

**Perché.** È la regola più semplice da ricordare e non penalizza nessuno.

## D7 · Cosa è stato tolto dalla scatola

**Decisione.** Tolti carte azione, modalità cooperativa, collezione, solitario, secondo mazzo e i 100 gettoni separati. Resta un solo modulo facoltativo, la Puntata: prima della rivelazione si posano 1 o 2 monete sulla tessera, raddoppiate se si indovina e perse se si sbaglia.

**Perché.** L'obiettivo è un gioco semplice, veloce e accattivante: regole su una pagina, scatola piccola, prezzo da regalo (15–20 €). La Puntata aggiunge rischio senza nuovi componenti. Solitario e cooperativa si potranno ripensare per la Finestra e pubblicare come regole gratuite.

## D8 · Mazzo del prototipo

**Decisione.** 120 carte, 20 per epoca, prima i livelli 1–2, senza temi delicati. (Il numero di carte è superato da D21: il mazzo del prototipo diventa la scatola base da 220 carte.)

**Perché.** I playtest devono coinvolgere anche famiglie e persone non appassionate; 20 carte per epoca bastano per partite variate.

## D9 · Età in scatola: 10+ (provvisoria)

**Decisione.** Sul regolamento c'è «da 10 anni».

**Perché.** I materiali originali erano incoerenti (8+ in un documento, 12+ in un altro). Ragionare su «prima o dopo» è più facile che ricordare un anno, quindi 10+ è realistico. Da confermare nei playtest.

## D10 · Grafica

**Decisione.**
- Fronte «etichetta»: fondo avorio, cornice sottile, il fatto in Cardo e il simbolo dell'epoca in trasparenza.
- Retro «moneta»: anno al centro di una moneta coniata nel colore dell'epoca, titolo breve sopra, curiosità sotto.
- Illustrazioni: sei incisioni, una per epoca, invece di 300 disegni.
- Tessere A–D di sei colori, ognuna con un simbolo; monete con un anno coniato.
- Palette e font dell'identità originale invariati.

**Perché.** Sul tavolo le carte stanno quasi sempre sul lato dell'anno, quindi il retro è la faccia che si vede di più. Il nome suggerisce i due temi: l'anno su una moneta e sull'etichetta di un vino. Sei incisioni danno unità alla serie a un costo sostenibile.

## D11 · Esempio del regolamento (superata da D32)

**Decisione.** Finestra 1492 – 1861 – 1969; fatto: Prima guerra mondiale (1914); un solo giocatore indovina e prende 2 monete; il Lettore toglie il 1492.

**Perché.** Il primo esempio (Termopili, date avanti Cristo) era difficile da seguire. Quello nuovo usa anni che tutti conoscono e mostra in poche righe sia il bonus da 2 monete sia la scelta del Lettore.

## D12 · Nome e sottotitolo: Millesimo – Ogni anno al suo posto

**Decisione.** Il nome resta «Millesimo». Il sottotitolo è «Ogni anno al suo posto», proposto da Giovanni. «La Finestra» resta il nome della fila di carte nel regolamento, non è più il sottotitolo.

**Perché.**
- «Millesimo» è corto, italiano, ricercato e già disegnato; con le monete è diventato il tema stesso del gioco. Nella ricerca non sono emersi giochi pubblicati con lo stesso nome.
- Il sottotitolo dice cosa si fa e richiama il modo di dire «ogni cosa al suo posto».
- Il sottotitolo non nomina la storia di proposito: così vale anche per espansioni su altri temi (vedi D13).

**Alternative scartate.**
- «La Finestra» come sottotitolo: fa pensare a una casa, non dice cosa fa il gioco.
- «Prima, dopo o in mezzo?»: troppo vicino a «Prima o Dopo» di Treccani.
- «Interregno» come nome: esistono già più giochi di carte chiamati Interregnum, uno del 2026.
- «Spartiacque» e «Nel mezzo»: validi ma meno immediati, o troppo generici per un marchio.

## D13 · Linea di prodotto

**Decisione.** La scatola base è «Millesimo · Storia». Le espansioni cambiano tema (Cinema, Musica, Invenzioni, Sport, Italia, Sicilia…) con lo stesso nome, sottotitolo e regole, in mazzi da circa 110 carte mescolabili con la base (superato da D24: nuove scatole autonome da 220 carte).

**Perché.** Il meccanismo funziona con qualsiasi cosa abbia una data e gli anni sono confrontabili tra temi diversi. È il modello che fa vivere Timeline, Anno Domini e Smart10. Le espansioni dovranno avere molti anni che «si incastrano» con quelli della base, così mescolare due scatole produce turni tesi.

## D14 · Generatore delle carte

**Decisione.**
- La modalità «finestra» è quella predefinita di `genera_carte.py`.
- Nuovo campo facoltativo `breve` nel JSON, per i titoli lunghi sul retro.
- Nella vecchia modalità A–D la risposta giusta viene spostata in una posizione casuale, mantenendo la distanza delle date sbagliate (si disattiva con `--senza-ribilancia`).
- Nuovi script: `mazzo_prototipo.py` (scelta del mazzo) e `materiali_finestra.py` (plancia, tessere, monete, regolamento).

**Perché.** Nel file 601–900 la risposta giusta era «B» in 293 carte su 300 e il generatore non rimescolava: «rispondi sempre B» diventava una strategia vincente. Dopo la correzione la distribuzione è 59/81/94/66.

## D15 · Organizzazione del lavoro

**Decisione.**
- Repository GitHub `rojo1975/millesimo`, privato finché il gioco non è pubblicato o proposto a un editore; collegamento diretto a GitHub invece di scaricare archivi.
- Niente file zip: i file aggiornati si inviano singolarmente.
- Questo registro si aggiorna a ogni modifica importante.

**Perché.** Il repository contiene idea, regole e contenuti del gioco. Un registro unico evita di dover ricostruire più avanti il motivo di ogni scelta.

## D16 · Ogni carta ha una fonte autorevole verificata

**Decisione.**
- Nel JSON ogni carta ha il campo `fonte` con: opera, voce, url, stato, data del controllo e una nota facoltativa.
- Lo stato vale «verificata» solo quando la fonte è stata aperta e conferma sia l'evento sia l'anno; altrimenti resta «proposta».
- Sono ammesse come verificate solo fonti autorevoli e professionali: enciclopedie professionali (Treccani, Britannica, Oxford), istituzioni, musei, archivi, editori accademici. L'elenco sta in `generatore/fonti_autorevoli.json`. Il 17 dicembre 2026 Giovanni ha chiesto di poter usare all'occorrenza CERN, NASA, Santa Sede, CIO, FIFA e OMS: i siti ufficiali di questi enti (home.cern e cern.ch, nasa.gov, vatican.va, olympics.com e olympic.org, fifa.com, who.int) sono ammessi come fonti verificate, insieme ai loro sottodomini.
- Wikipedia, siti di appunti, wiki amatoriali e video sono esclusi: il generatore rifiuta il JSON se una di queste fonti è marcata «verificata».
- Il generatore dice quante carte hanno una fonte verificata. Con `--solo-verificate` stampa solo quelle, con `--stampa-fonte` scrive il nome della fonte in piccolo sul retro.

**Perché.** Il gioco si basa sulla fiducia nell'anno scritto sulla carta: un errore rovina la partita e la credibilità del prodotto, soprattutto se va in libreria o a scuola. Una fonte per carta, controllata e professionale, permette di rispondere a ogni contestazione.

**Alternative scartate.**
- Fonti generali per epoca, come nel documento di verifica originale: non permettono di controllare una singola carta.
- La ricerca automatica su Wikipedia di `verifica_fonti.py`: non è una fonte professionale e sbaglia abbinamenti (la carta 1, le prime Olimpiadi del 776 a.C., era abbinata alla voce sulle Olimpiadi di Pechino 2008). Resta solo come strumento per trovare spunti.

**Stato al 17 dicembre 2026.** Formato e controlli pronti. Antichità: 20 carte su 20 verificate su Treccani. Per 4 carte il testo e l'anno sono stati cambiati su richiesta di Giovanni, in base a quello che riporta Treccani:
- Piramide di Cheope: ora «Inizia il regno del faraone Cheope, costruttore della Grande Piramide», 2589 a.C. circa (Treccani data il regno al 2589-2566 a.C. e non la costruzione; prima 2560 a.C.).
- Pantheon: ora «Agrippa completa la costruzione del primo Pantheon a Roma», 25 a.C. (Treccani riporta Dione Cassio; per l'edificio di Adriano non dà nessun anno; prima 125). La curiosità è stata cambiata di conseguenza.
- Traiano: ora «Inizia la seconda guerra dacica di Traiano», 105 (Treccani data l'inizio della campagna, non la conquista; prima 106).
- Buddha: ora 560 a.C. circa (Treccani dice «intorno al 560 a.C.»; prima 563 a.C., data tradizionale).
- Editto di Milano: anno 313 confermato dalle voci Editto e Licinio; titolo ora «Editto di Milano: Costantino dichiara lecita ovunque la religione cristiana». La prima fonte provata, la voce «Costantino», era un'altra persona (fondatore dei pauliciani) e non è stata usata.
Le curiosità non sono coperte dalla fonte. Tre verifiche sono parziali e hanno la nota nel JSON: Romolo Augustolo (476 ricavato dalla fine del regno 475-476), Augusto (morte 14 d.C., successione di Tiberio non controllata), Crasso (53 a.C., non controllati Carre e triumvirato). 
Totale prototipo (120 carte), al 17 dicembre 2026: 120 verificate (109 su Treccani, 11 su fonti istituzionali), 0 in «proposta», 0 senza fonte. Dettaglio per epoca sotto.

Medioevo: 20 carte su 20 verificate su Treccani. Due carte sono state cambiate in base a Treccani:
- Boccaccio: ora «inizia a scrivere il Decameron (data incerta)», 1349 (Treccani: «forse negli anni 1349-53»; prima 1348).
- Poitiers: ora 733 (Treccani, voce Carlo Martello: battaglia del 17 ottobre 733; prima 732).
Le carte di Marco Polo (Treccani cita il 1298 per la cattura a Curzola, non per la dettatura del Milione) e di San Francesco (nessuna voce confermava il 1209) sono state sostituite (vedi «Carte sostituite»). Verifiche parziali con nota nel JSON: Legnano (voce sulla città), Montecassino («verso il 529»), Notre-Dame (voce Parigi, «1163-1246»).
Carte doppie: lo stesso evento compariva due volte (Scisma d'Oriente 23 e 31, Legnano 22 e 35, abiura di Galileo 58 e 59, pila di Volta 52 e 71, Trafalgar 61 e 66). Le seconde carte sono state sostituite con fatti nuovi verificati su Treccani: 31 Magna Charta (1215), 35 battaglia di Hastings (1066), 59 Pace di Vestfalia (1648), 71 battaglia di Waterloo (1815), 66 Garibaldi e la spedizione dei Mille (1860).

Età moderna: 20 su 20 verificate (Vivaldi, Cook, Gioconda ed Encyclopédie sono state sostituite: la voce non confermava l'anno della carta).
Ottocento: 20 su 20 verificate (Mazzini e la Giovine Italia e la Nona di Beethoven, di cui Treccani data la composizione 1819-23 e non la prima del 1824, sono state sostituite).
Novecento: 20 su 20 verificate (Einstein 1905, discorso di King e abdicazione di Edoardo VIII sono state sostituite).
Seconda tornata di sostituzioni (17 dicembre 2026, su richiesta di Giovanni): le 10 carte che avevano una fonte ma non il riscontro dell'anno sono state sostituite con eventi verificati su Treccani: 25 Marco Polo → i crociati conquistano Gerusalemme, 1099 (voci Gerusalemme e Crociate); 50 Vivaldi → Costantinopoli cade in mano ai Turchi, 1453 (voce Costantinopoli); 54 Cook → Colombo sbarca nelle Bahama, 12 ottobre 1492 (voce Colombo, Cristoforo); 55 Gioconda → battaglia di Lepanto, 7 ottobre 1571 (voce Lepanto); 56 Encyclopédie → presa della Bastiglia, 14 luglio 1789 (voci Bastiglia e Rivoluzione francese); 67 Mazzini → inizia la guerra di Crimea, 1853 (voce Crimea, guerra di); 72 Beethoven → Abraham Lincoln assassinato, 1865 (voce Lincoln: la voce dice «fu ucciso» e indica il 1865 come anno di morte, ma non il giorno); 83 Einstein → attentato di Sarajevo, 28 giugno 1914 (voci Sarajevo e Guerra mondiale, Prima); 88 King → Hiroshima, prima bomba atomica, 6 agosto 1945 (voce Hiroshima); 89 Edoardo VIII → referendum del 2 giugno 1946 e nascita della Repubblica (voce Italiana, Repubblica). Le curiosità sono state riscritte con quello che dicono le voci.
Terza tornata, anni uguali (17 dicembre 2026, su richiesta di Giovanni): le nove coppie di carte con lo stesso anno sono state risolte sostituendo una carta per coppia con un evento di un anno non ancora usato, verificato su Treccani: 47 conquista azteca di Cortés (1521) → Sacco di Roma, 1527 (voce Roma: 6 maggio 1527); 62 guerra civile americana (1861) → inaugurazione del Canale di Suez, 1869 (voce Suez: 17 novembre 1869); 75 Aida (1871) → prima ferrovia italiana Napoli-Portici, 1839 (voce Ferrovia); 85 Canale di Panama (1914) → assassinio di John F. Kennedy, 1963 (voce Kennedy: 22 novembre 1963); 99 Rivoluzione d'ottobre (1917) → inizia la guerra civile spagnola, 1936 (voce Spagna: «guerra civile (1936-39, un milione di morti)»); 110 Twitter (2006) → Apple realizza l'iPhone, 2007 (voce Iphone); 102 ISS (2011) → entrano in circolazione le banconote in euro, 2002 (voce Euro: 1° gennaio 2002); 112 Londra 2012 (2012) → uragano Katrina a New Orleans, 2005 (voce New Orleans); 104 Tokyo 2021 (2021) → Lehman Brothers chiede le procedure fallimentari, settembre 2008 (voce Lehman Brothers). Dove un evento era già verificato su una fonte istituzionale (ISS su NASA, Londra su CIO) la fonte è stata sostituita con quella Treccani. Obama 2008 e Brexit 2016 sarebbero state alternative, ma Treccani non ha una voce con quello slug e non sono state usate. Nel prototipo ora ogni carta ha un anno diverso.
Carte sostituite (17 dicembre 2026, su richiesta di Giovanni) perché nessuna fonte autorevole confermava evento e anno: 39 San Francesco 1209 → Carlo Magno incoronato imperatore, 800 (Treccani, voce Sacro romano impero: 25 dicembre dell'800, in San Pietro, da Leone III); 65 Napoleone imperatore 1804 → Cinque giornate di Milano, 1848 (voce Milano, Cinque giornate di: 18-22 marzo 1848; voce Risorgimento); 73 Benz 1886 → Darwin pubblica L'origine delle specie, 1859 (voce Darwin); 81 Mondiale 1934 → Caduta del Muro di Berlino, 1989 (voce Berlino: 9 novembre 1989); 92 Premi Nobel 1901 → Apollo 11 sulla Luna, 1969 (voce Luna: 20 luglio 1969); 94 Battaglia d'Inghilterra 1940 → Affondamento del Titanic, 1912 (voce Titanic: 14 aprile 1912, circa 1500 vittime); 99 Wall Street 1929 → Rivoluzione d'ottobre in Russia, 1917 (voce Ottobre, rivoluzione d': 25-26 ottobre 1917, 7-8 novembre nel calendario gregoriano). Le curiosità sono state riscritte con quello che dicono le voci. Le carte sostituite sono eventi molto noti, di livello 1-2, Le lettere delle risposte giuste contano solo nella vecchia modalità A–D (nella Finestra non si usano): nel prototipo la B è la più frequente e le carte nuove della seconda tornata sono state messe su A, C e D per ridurre lo squilibrio.
Dal 2000: 20 carte su 20 verificate. 9 su Treccani; 11 su fonti istituzionali, perché gli eventi recenti sono poco coperti da Treccani: CERN (Higgs 2012), NASA (eclissi 2024, Perseverance 2021), Santa Sede (Leone XIV 2025, Francesco 2013), CIO (Soči 2014), FIFA (Mondiale 2006), OMS (vaccino Pfizer/BioNTech 2020), UNESCO (Notre-Dame 2019), ESA (Cristoforetti 2022), Parlamento europeo (Cambridge Analytica 2018).
Testi cambiati per aderire alla fonte: Higgs «il CERN annuncia l'osservazione di una particella compatibile con il bosone di Higgs» (4 luglio 2012); vaccino «il Regno Unito autorizza il vaccino anti-Covid Pfizer/BioNTech» (la scheda OMS del 4 dicembre 2020 cita l'autorizzazione dell'MHRA, ma non dice che sia stata la prima); Leone XIV senza «primo papa nato negli Stati Uniti» (non è sul sito della Santa Sede). Cambridge Analytica: fonte il Parlamento europeo (risoluzione 2018/2855, audizioni giugno-luglio 2018); la carta resta sul 2018.

Testi cambiati in base a Treccani in questa tornata: Volta «annuncia l'invenzione della pila» (1800: scoperta a fine 1799, annuncio il 20 marzo 1800); Bell «presenta la domanda di brevetto» (6 febbraio 1876); Porta Pia «l'esercito italiano occupa Roma» (20 settembre 1870, Roma capitale è del 1871); Topolino «Walt Disney crea Topolino» (1928, la voce non cita Steamboat Willie).

Quarta tornata, 100 carte nuove per arrivare a 220 (17 dicembre 2026, su richiesta di Giovanni, vedi D21): prese dai 900 fatti (tranne Pompei, nuova) e inserite nel mazzo solo dopo aver trovato una fonte che confermasse evento e anno; i candidati senza riscontro sono stati scartati e sostituiti (per esempio il primo volo in mongolfiera 1783, la cattura di Atahualpa 1532, Gutenberg 1455 perché la voce dà «1454 e 1455»). Il mazzo è ora di 220 carte, numerate 1–220: le nuove sono 121–220, in ordine di epoca. Risultato: 220 carte verificate, 0 in «proposta», 0 senza fonte; 202 su Treccani e 18 su fonti istituzionali; nessun anno ripetuto su tutte le 220.
Testi cambiati per aderire alla fonte: Spagna 711 «Gli Arabi iniziano la conquista della Spagna visigota» (la voce dice «Arabi», non «arabo-berbere»); Gengis Khan 1206 «Una dieta mongola riconosce Temüjin come Gengis Khan» (la voce: sovranità «riconosciuta nel 1206 da una dieta panmongola»); Marco Polo 1271 «parte per il viaggio in Asia verso la corte del Gran Khan» (la voce: «Partito (1271) da Laiazzo»); Giovanna d'Arco 1429 «guida l'esercito francese in soccorso di Orléans» (la voce: «che andava a soccorrere Orléans»); Champollion 1822 «riesce a decifrare i geroglifici» (la voce: «riuscì a decifrare»); Penny Black 1840 «il primo francobollo della storia» (la voce non dice «adesivo»); Esposizione universale 1851 «Si apre a Londra la prima Esposizione universale» (la voce non nomina il Crystal Palace). L'armistizio del 1918 è diventato «Armistizio di Villa Giusti: l'Austria-Ungheria cessa le ostilità», 3 novembre 1918 (voce Villa Giusti), perché l'armistizio con la Germania dell'11 novembre non è stato verificato. Curiosità corrette: incendio di Roma 64 (la voce Incendio dà «tre giorni» per l'incendio dell'80 sotto Tito, non per quello del 64: tolti i «sei giorni», resta l'accusa ai cristiani secondo Tacito); Convenzione di Ginevra 1864 (la Croce Rossa non nasce nello stesso anno: la voce dice che nasce «sotto gli auspici» della convenzione).
Dal 2000 resta a 26 carte (27 prima della correzione di D23) perché con un anno diverso per ogni carta gli anni 2000–2025 liberi erano 7; le 7 nuove sono tutte su fonti istituzionali: Columbia 2003 (NASA), pandemia H1N1 2009 (OMS, comunicato dell'11 giugno 2009), Mondiale in Sudafrica 2010 (FIFA), New Horizons su Plutone 2015 (NASA), Rio 2016 (CIO), Cassini 2017 (NASA), Euclid 2023 (ESA). Le curiosità non sono coperte dalla fonte, come per le prime 120.

**Metodo.** Le voci si aprono con il browser integrato (accesso a treccani.it concesso), leggendo il testo di ogni voce e cercando l'anno: la ricerca web non restituisce pagine Treccani o Britannica e l'apertura diretta dei link è bloccata. Il titolo della voce va controllato, perché il nome da solo può dare un'altra pagina (`/virgilio/` è il comune di Mantova). Per trovare la voce giusta serve la ricerca interna di Treccani (`/enciclopedia/ricerca/<testo>/`): il nome esatto (slug) ha spesso un suffisso come `_(Enciclopedia-Italiana)` o `_(Dizionario-di-Storia)`. La voce è accettata solo se l'anno compare vicino alle parole dell'evento nel testo.

## D17 · Ordine di aggiornamento: prima questo registro, poi GitHub

**Decisione.** A ogni modifica importante si aggiorna prima `decisioni.md` nel progetto e solo dopo si fa commit e push sul repository.

**Perché.** Il registro è il riferimento delle scelte: il repository deve rispecchiarlo, non il contrario. Richiesto da Giovanni il 17 dicembre 2026, dopo che l'avanzamento delle fonti era stato pubblicato su GitHub prima di aggiornare il progetto.

## D18 · Lettere delle risposte giuste bilanciate nei JSON, per le carte di oggi e di domani

**Decisione.**
- Ogni file di carte con risposte A–D ha le quattro lettere al 25% (±1 carta). Il 17 dicembre 2026 sono stati bilanciati `prototipo_finestra.json` (prima A 22%, B 40%, C 22%, D 16%) e i tre `millesimo_bilanciato_*.json` (per il file 601-900 prima A 9%, B 73%, C 11%, D 7%). Ora ogni lettera ha 30 carte su 120 nel prototipo e 75 su 300 in ciascuno degli altri tre.
- Nuovo script `generatore/bilancia_lettere.py`: mostra la distribuzione e con `--scrivi` la riporta al 25%. Le carte con una lettera già in quota restano come sono; le altre vengono spostate su una lettera sotto quota con la stessa funzione `ribilancia` del generatore (date sbagliate alla stessa distanza, specchiate prima o dopo, sempre in ordine crescente; solo se serve, distanze ritoccate di poco). Anno e fatto della carta non cambiano. È ripetibile: su un file già bilanciato non cambia niente.
- `genera_carte.py` ora guarda le lettere nel JSON: se sono entro il 25% ±5 punti le lascia come sono, altrimenti avvisa («Lettere delle risposte giuste sbilanciate…») e le sposta a caso nel PDF come prima.
- Regola di lavoro: ogni volta che si aggiungono o si cambiano carte si lancia `bilancia_lettere.py --scrivi` sul file.

**Perché.** Con una lettera giusta nel 40–70% dei casi nella vecchia modalità A–D si indovina senza conoscere la storia: era già il problema dei 601-900 originali (D14). Nella Finestra le lettere non si usano, ma i dati restano coerenti se si riprende la modalità classica o si usano le carte nelle espansioni. Lo spostamento a caso del solo PDF non sistemava i file, quindi chi li apriva o li filtrava vedeva ancora l'errore.

**Limiti.** Alcune carte di anni vicini al 2025 non possono avere tutti gli errori dopo la risposta: lì si usano date sbagliate prima. Le date sbagliate nel futuro (2026–2029) che c'erano nei file sono state tolte (D23). Con il mazzo da 220 carte (D21) il prototipo è stato ribilanciato: 55 carte per lettera, senza toccare le prime 120.

## D19 · App locale per gestire le carte

**Decisione.**
- Un'app web locale in Python (Flask), nella cartella `app/` del repository, si avvia con un comando e si apre nel browser su `localhost`. La usa solo Giovanni, sul suo PC.
- I file JSON restano la fonte dei dati: l'app li legge e li riscrive nello stesso formato, senza database.
- L'app importa le funzioni di `genera_carte.py` e `bilancia_lettere.py` (normalizzazione, fonti autorevoli, bilanciamento delle lettere, PDF), così app e generatore danno gli stessi risultati.
- Funzioni: elenco carte con filtri e ricerca; scheda della carta con tutti i campi e le fonti; controlli (errori del generatore, fonte non autorevole, anni uguali, opzioni non in ordine, date nel futuro, titoli doppi, titolo lungo senza `breve`); pannello del mazzo con epoche, lettere A–D, livelli e fonti; pulsante «Bilancia lettere»; anteprima PDF della carta; commit (e push facoltativo) dall'app.

**Perché.** Modificare a mano JSON da 120–300 carte è lento e facile da sbagliare, e i controlli oggi si vedono solo lanciando il generatore. Un database (SQLite, Datasette) avrebbe richiesto esportazioni a ogni modifica; un artifact su claude.ai non può scrivere nel repository. Giovanni ha chiesto i commit dall'app.

## D20 · Simboli delle epoche

**Decisione.** Un oggetto rappresentativo per epoca, a tratto uniforme con angoli arrotondati: Antichità il tempio, Medioevo lo scudo crociato, Età moderna la bussola, Ottocento la lampadina, Novecento l'aereo, Dal 2000 lo smartphone. Rispetto ai simboli dell'identità visiva originale cambiano il Medioevo (prima la torre), l'Ottocento (prima l'ingranaggio) e il disegno dello smartphone (ora solo contorno con due tacche, senza righe di testo). Scelti da Giovanni il 17 dicembre 2026. Valgono anche come soggetto delle sei incisioni (D10).

**Perché.**
- Giovanni voleva oggetti che rappresentino ciascuna epoca, non un tema unico (scartate le serie «il tempo», «le monete», «la scrittura»).
- I simboli devono leggersi stampati piccoli: sulle carte misurano 5,4 mm (fascia del fronte), 4,6 mm (moneta del retro) e 3,6–4,2 mm (tessere). Provati a quella dimensione: si riconoscono tutti. Torre e ingranaggio erano meno chiari dello scudo e della lampadina. Scartati perché illeggibili sotto i 6 mm: caravella, cannocchiale, drone, tricorno, elmi, visore, alloro.
- Disegni nuovi, fatti per il progetto: nessuna licenza di terzi.

**Da controllare in stampa.** La lampadina è il simbolo più debole: a 4–5 mm il filamento si perde. Se nella prova di stampa non si legge, si toglie il filamento e restano bulbo e attacco.

## D21 · Scatola base da 220 carte

**Decisione.** La scatola base «Millesimo · Storia» ha 220 carte. Il mazzo del prototipo passa da 120 a 220 carte: le 120 già verificate restano, le altre 100 si prendono dai 900 fatti esistenti e si verificano con le stesse regole delle prime (D16: fonte autorevole per ogni carta, testo e anno allineati alla fonte, nessun anno ripetuto, lettere A–D al 25%). Le espansioni restano da circa 110 carte (D13). Deciso da Giovanni il 17 dicembre 2026.

**Perché.**
- Una partita usa circa 15–18 carte (3 della finestra più 12–15 turni). Con 120 carte si fanno circa 7 partite prima di rivedere le stesse carte, con 220 circa 13, con 300 circa 18. In un gioco in cui conta l'anno, una carta già vista perde quasi tutto il suo valore, quindi 120 carte si esauriscono in un paio di serate.
- 220 carte tengono la scatola piccola e il prezzo da regalo (15–20 €, D7) e richiedono meno verifiche delle fonti di 300.
- Le espansioni da circa 110 carte si sommano alla base e allungano la vita del gioco.

**Alternative scartate.** 120 carte (troppo poche); 300 carte (più costo di verifica e di stampa, senza un vantaggio immediato).

**Distribuzione per epoca.** Non più 20 per epoca (220 non si divide per sei) e non uguale per tutte: con un anno diverso per ogni carta, «Dal 2000» ha solo 26 anni disponibili (2000–2025) e 19 sono già usati, quindi ne restano 7. Obiettivo: Antichità 39, Medioevo 39, Età moderna 39, Ottocento 38, Novecento 38, Dal 2000 27. Si possono ripartire in modo diverso se in una epoca non si trovano abbastanza carte verificabili.

**Stato al 17 dicembre 2026.** Fatto: `prototipo_finestra.json` ha 220 carte: Antichità 39, Medioevo 39, Età moderna 39, Ottocento 38, Novecento 38, Dal 2000 27, esattamente come da obiettivo (poi corretta da D23 dopo il controllo delle epoche: Medioevo 38, Novecento 40, Dal 2000 26). Tutte con fonte verificata (vedi D16), tutte con un anno diverso, lettere A–D 55 ciascuna (D18). Le 120 carte precedenti non sono state toccate. Le carte nuove comprendono anche 22 di livello 3 e 11 di livello 1 (67 di livello 2): il vincolo «prima i livelli 1–2» di D8 valeva per le 120 del prototipo, ma tra i fatti verificabili con una fonte autorevole c'erano troppo pochi livelli 1–2.

**Conseguenze.** Il regolamento (`docs/regole-la-finestra.md`), il README, la guida `generatore/Uso.txt` e `materiali_finestra.py` dicevano «120 carte» perché descrivevano il prototipo: ora dicono 220. I PDF di stampa si rigenerano solo a mazzo definitivo.

## D22 · Verifica del marchio «Millesimo» (prima ricerca, 17 dicembre 2026)

**Decisione.** Il nome «Millesimo» resta, ma la registrazione non è ancora libera da dubbi: prima di stampare o di depositare serve una verifica ufficiale su UIBM ed EUIPO, meglio con un consulente di marchi. Nessuna decisione di cambiare nome.

**Cosa è stato controllato.** Ricerca su TMview (banca dati di EUIPO che raccoglie UIBM, EUIPO, WIPO e altri uffici; non è un registro ufficiale e non ha effetto giuridico) con il nome esatto e con nomi simili (Millesima, Millesime, Millesimi, Millennio, Milesimo). Ricerca web di giochi o libri con lo stesso nome.

**Risultati.**
- Nessun marchio «Millesimo» nella classe 28 (giochi), né nell'UE (EUIPO), né come registrazione internazionale (WIPO). Nessun gioco o libro con questo nome è emerso dal web.
- Italia, MILLESIMO (parola), classi 9 («software») e 36 («amministrazione condominiale»), titolare L'Informatica di Gemma Stefano, domanda 18/03/2019, registrato il 09/09/2019 (n. 2019000013609); scadenza prevista intorno a marzo 2029. Interessa se uscirà una versione digitale (classe 9).
- Italia, MILLESIMO, classi 16, 35, 36, 38, 41, 42, titolari Franco Cicogna e Cariplo, domanda 09/07/1993, registrato il 12/04/1996 (n. 674958). Le classi 16 (materiale didattico, schede) e 41 (istruzione e informazione) toccano il campo di un gioco storico. In TMview risulta «Registrato», ma l'unico rinnovo annotato è del 2003: i rinnovi del 2013 e del 2023 non compaiono, quindi potrebbe essere scaduto. Da confermare sulla banca dati UIBM.
- Marchi con parole simili ma diverse (MILLESIME e Millesima francesi, per lo più vino e carta; MILLENNIA di Paradox, videogioco) non si sovrappongono in modo evidente.

**Perché non basta.** Un nome identico registrato in classi vicine può bloccare o contestare un deposito, anche se il prodotto è diverso; la valutazione di somiglianza spetta all'ufficio e ai tribunali. La verifica non ha coperto i marchi non registrati usati nel commercio.

**Da fare.** Controllare su UIBM e EUIPO eSearch lo stato dei due marchi italiani; se il marchio 1993 è scaduto si può procedere; altrimenti valutare un accordo o un nome diverso per il prodotto fisico. Depositare «Millesimo» nelle classi 28, 16 e 41 (e 9 per l'app) solo dopo.

## D23 · Regola delle epoche e date sbagliate nel futuro tolte (confini di Novecento e ultima epoca superati da D27)

**Decisione.**
- Epoche ricavate dall'anno: Antichità fino al 476, Medioevo 477–1452, Età moderna 1453–1799, Ottocento 1800–1900, Novecento 1901–1999, «Dal 2000» dal 2000 in poi. Il 2000 sta in «Dal 2000» perché lo dice il nome dell'epoca; l'Età moderna comincia con il 1453, la caduta di Costantinopoli (scelto da Giovanni il 17 dicembre 2026; proposto era il 1492, convenzione scolastica italiana). Prima il generatore metteva il 2000 nel Novecento e l'Età moderna al 1500.
- Corrette le epoche che non corrispondevano all'anno. Nel prototipo, 4 carte: Bosworth 1485 (era Medioevo, ora Età moderna), Volta 1800 (era Età moderna, ora Ottocento), Verdi 1901 (era Ottocento, ora Novecento), Harry Potter 1997 (era «Dal 2000», ora Novecento); Costantinopoli 1453 resta Età moderna. Nei tre file `millesimo_bilanciato_*` 19 etichette (carte 91–96, 590, 667–674, 682, 692, 739, 791); i file originali `millesimo_carte_*` non sono stati toccati.
- Distribuzione del prototipo: Antichità 39, Medioevo 38, Età moderna 39, Ottocento 38, Novecento 40, Dal 2000 26 (totale 220; corregge i numeri di D21). «Dal 2000» è piena: tutti i 26 anni 2000–2025 sono usati una volta.
- Tolte dai file le date sbagliate nel futuro: carte 107 e 899 (Leone XIV: ora 2021, 2023, 2024, 2025, giusta 2025), 852 (Giochi di Milano-Cortina: 2022, 2024, 2025, 2026, giusta 2026), 298 (Parigi: 2019, 2023, 2024, 2025, giusta 2024). L'anno giusto non cambia, cambia la lettera (107 da A a D, 852 da C a D, 899 da A a D, 298 da B a C). Per riavere 55 carte per lettera nel prototipo la carta 216 è passata da D ad A (cambiano solo le date sbagliate).

**Perché.**
- Una data nel futuro è sbagliata a colpo d'occhio e regala la risposta senza sapere la storia.
- L'epoca decide icona e colore della carta: un'etichetta che non corrisponde all'anno stampa il simbolo sbagliato (l'aereo su una carta del 1997 era «Dal 2000», lo smartphone). Una sola regola, scritta nel README, evita nuove incoerenze.

**Limite.** Nel file 601-900 la D resta a 77 su 300 invece di 75: le carte 899 e 900 hanno la risposta nel 2025 e senza date future non possono stare in A.

## D24 · Nuove scatole: mazzi autonomi da 220 carte, non espansioni da 110

**Decisione.** Le nuove scatole «Millesimo · …» sono mazzi autonomi da 220 carte, con anni tutti diversi al suo interno, giocabili da soli. Non devono più evitare gli anni della scatola base. Sostituisce l'idea di tre espansioni da circa 110 carte mescolabili con la base (D13). Proposto da Giovanni il 17 dicembre 2026, quando per fare tre espansioni da 110 dal primo file da 300 è emerso il problema della sovrapposizione degli anni.

**Perché.**
- Una espansione da mescolare con la base dovrebbe usare anni diversi dai 220 della base. Con quella regola, dei 900 fatti solo 292 hanno un anno libero e l'epoca «Dal 2000» è già piena (26 anni, tutti usati). Tre espansioni da 110 sarebbero state impossibili senza ripetere anni.
- Un mazzo separato si gioca da solo: dentro la scatola gli anni sono tutti diversi, come nella base (D16), e può avere la stessa distribuzione per epoche. Se qualcuno mescola due scatole, un anno uguale a una carta della finestra vale già con la regola D6.
- Resta il vantaggio commerciale di D13: stesso nome, sottotitolo e regole, un'altra scatola da regalare.

**Controllo del primo file da 300 (`millesimo_bilanciato_1_300.json`).** 300 carte, nessuna con fonte; 92 hanno lo stesso titolo di carte già nel mazzo base; 45 ripetono un anno già presente nel file (il 2004 compare 4 volte); 30 hanno un tema delicato. Nel file 601-900 otto carte (681, 683, 685, 687, 777, 789, 792, 793) hanno un titolo di lavoro non finito, con «?» o «No:»: escluse da ogni mazzo.

**Quanti mazzi si possono fare con i 900 fatti.** Tolti gli eventi già nella base, i doppioni tra i file, i titoli non finiti e le carte con tema delicato, restano 455 eventi con 349 anni diversi. Un secondo mazzo da 220 si fa; un terzo no: con anni tutti diversi in ogni mazzo, due mazzi nuovi possono avere al massimo circa 412 carte contro le 440 necessarie, anche prima di contare che «Dal 2000» ha solo 26 anni per mazzo. Per un terzo mazzo servono almeno circa 30 fatti nuovi, soprattutto per «Dal 2000», o si accettano temi delicati.

**Stato al 17 dicembre 2026.** Creato `generatore/mazzo_storia_2.json` (nome provvisorio): 220 carte numerate 221–440, costruite dai 900 fatti con questi criteri: eventi non già nella base, senza temi delicati, titolo completo, per ogni anno la carta più accessibile, scelta distribuita nel tempo dentro l'epoca. Distribuzione: Antichità 40, Medioevo 40, Età moderna 40, Ottocento 38, Novecento 37, Dal 2000 25 (mancano il 2000 e il 2017). Livelli: 27 di livello 1, 142 di livello 2, 51 di livello 3. 220 anni tutti diversi; 66 coincidono con anni della base. Epoche coerenti con la regola di D23, nessuna data nel futuro, nessun titolo ripetuto. Lettere A–D: A 53, B 55, C 55, D 57 (24–26%): le carte 439 e 440, con risposta nel 2025–2026, non possono stare in A.
**Da fare prima di stampare:** nessuna carta ha una fonte verificata (0 su 220): vanno verificate con le regole di D16, come per la base. La carta 439 (Giubileo «ha inizio» nel 2025) va controllata: l'apertura è del 24 dicembre 2024. Le curiosità non sono controllate. (Fatto il 17 dicembre 2026: vedi D25.)

## D25 · Verifica del secondo mazzo da 220 e temi delicati ammessi

**Decisione.**
- Giovanni (17 dicembre 2026) ha chiesto di verificare le fonti di `mazzo_storia_2.json` e ha dato l'ok ai temi delicati: un terzo mazzo da 220 diventa possibile (non ancora fatto).
- Le 220 carte del secondo mazzo hanno ora una fonte verificata, con le regole di D16: 206 su Treccani, 14 su fonti istituzionali (UNESCO, CIO, ONU, FIFA, EUR-Lex, NASA, Santa Sede). Testo e anno sono stati allineati alla fonte quando divergevano.
- Controlli finali: 220 carte verificate, 0 in «proposta», 0 senza fonte; 220 anni tutti diversi; nessuna opzione nel futuro oltre la risposta giusta (436 e 440 hanno 2026 tra le opzioni, come prima); epoche coerenti con D23; lettere A 52, B 55, C 56, D 57 (24–26%); nessun errore nei controlli dell'app.

**Carte cambiate per aderire a Treccani** (nuovo testo e/o nuovo anno):
- Anni cambiati: Menes 3000 a.C. circa (era 3100, ora «data convenzionale»); Cheope: ora «Fine del regno», 2566 a.C. (regno 2589-2566; era la costruzione, 2560); Tutankhamon: ora «Fine del regno», 1327 a.C. (regno 1336-1327; era 1332); Siracusa 735 a.C. (data tradizionale; era 733); Pantheon: ora «trasformato in chiesa cristiana», 609, epoca Medioevo (Treccani non dà l'anno della ricostruzione di Adriano; era 125); Guido d'Arezzo: ora «Muore…», 1050 (era l'invenzione della notazione, 1025); Versailles: ora «Luigi XIV trasferisce la corte», 1682 (era l'inizio dei lavori, 1661).
- Testi cambiati con lo stesso anno: Euclide «attivo ad Alessandria intorno al 300 a.C.»; Biblioteca di Alessandria «secondo la tradizione» (la voce dice «dev'essere andata distrutta»); Traiano «riduce la Dacia a provincia» (106); Giustiniano «pubblica l'edizione definitiva del Codice» (534); Santa Sofia «completata» (537, la voce dà 532-537); Simone de Montfort e i rappresentanti delle città (1265); Jacquerie (1358); Gutenberg e la Bibbia a 42 linee (verso il 1455); David di Michelangelo «collocato davanti a Palazzo Vecchio» (1504); Franklin (1752); Fulton e il Clermont (1807); Niépce (1826); Morse (1844, tolte le città: Treccani scrive New York–Baltimora, che è inesatto); Barbie (1959); Deledda (Nobel assegnato per il 1926, attribuito nel 1927); Accordo di Parigi «adottato alla COP21» (12 dicembre 2015); Giubileo «si celebra a Roma» (2025, aperto il 24 dicembre 2024; curiosità corretta sulla vigilia di Natale). In tutto 34 titoli cambiati.
- Carta 236 (abolizione del nexum, 287 a.C.): Treccani data la legge Poetelia tra il 326 e il 313 a.C. e il 287 a.C. è la legge Ortensia: la carta ora parla della legge Ortensia (287 a.C., confermato).

**Carte sostituite** (nessuna fonte autorevole confermava evento e anno), con fatti dai 900, verificati: 316 Taj Mahal → Fondazione della Royal Society, 1660; 325 Cristofori → Pace di Utrecht, 1713; 327 Vivaldi → Giordano Bruno arso a Roma, 1600 (tema delicato, ora ammesso); 372 La notte stellata → affare Dreyfus, 1894; 424 WhatsApp → record di Bolt sui 100 m, 2009 (CIO); 435 Euro 2020 → lancio del telescopio James Webb, 2021 (NASA; opzioni rifatte senza 2026).

**Perché.** Gli anni sulle carte devono reggere a una contestazione (D16). Le date approssimate o tradizionali (Menes, Cheope, Tutankhamon, Siracusa, XII Tavole, Gioconda 1503-1506, Giotto 1303-1305) sono dichiarate nel titolo o nella nota della fonte, e le opzioni sbagliate stanno a distanza tale che l'approssimazione non rende ambigua la risposta.

**Punti deboli da ricordare.** Gioconda (Treccani: dipinta tra il 1503 e il 1506; la carta usa l'inizio), Giotto (1303-1305, la carta usa il 1305), Cheope e Tutankhamon (date di regno approssimate), Biblioteca di Alessandria (distruzione discussa), affare Dreyfus (la voce dice «autunno 1894»). Le curiosità non sono coperte dalla fonte.

**Distribuzione.** Antichità 39, Medioevo 41, Età moderna 40, Ottocento 38, Novecento 37, Dal 2000 25 (mancano il 2000 e il 2017). Livelli: 24 di livello 1, 142 di livello 2, 54 di livello 3. 1 carta con tema delicato (Bruno).

**Terzo mazzo.** Prima del secondo mazzo, tolto quanto era già nella base, i 900 fatti davano 455 eventi senza temi delicati e 505 con. Il secondo mazzo ne usa 220: per un terzo ne restano circa 285 con i temi delicati (stima, non controllata evento per evento), contro i 220 necessari, ma con due limiti: «Dal 2000» ha al massimo 26 anni per mazzo e ogni carta va verificata come le altre. Da fare: scegliere i fatti, cercare carte nuove se «Dal 2000» non basta, verificare le fonti (D16).

## D26 · Analisi di mercato e verdetto sui due mazzi (18 dicembre 2026)

**Decisione.** Nessuna modifica a regole e carte per ora. Si adotta il verdetto del rapporto «Millesimo: analisi di mercato e verdetto sui due mazzi» (documento nel progetto, copia nel file di progetto `millesimo/Analisi Dic 2026.md`; la copia nel repository è stata tolta il 18 dicembre 2026 su richiesta di Giovanni): il gioco ha le basi del successo e i due mazzi da 220 carte vanno bene come scatola base e prima espansione, ma prima della stampa si fanno i playtest su tre varianti di regola e si ritoccano circa 45 carte (il 10%). Richiesto da Giovanni il 18 dicembre 2026 («rianalizza tutto e effettua una ricerca approfondita»).

**Concorrenti trovati.**
- Hitster (Jumbo, 2022): 308 carte musicali, 2-10 giocatori, 16+, app Spotify; il comunicato Jumbo di settembre 2026 dichiara oltre 10 milioni di copie, oltre 50 paesi e oltre 100 versioni (cifra dell'editore, non verificata); nella lista di raccomandazione del Spiel des Jahres 2023; edizioni italiane (Radio Italia, Rock).
- Timeline (Asmodee, 2012): 110 carte, 2-8 giocatori, 8+, circa 10 edizioni tematiche, 9,99-14,99 € in Italia; BGG 6,5 su 10; nessun totale di vendita dichiarato. Timeline Twist (2023) è la versione cooperativa.
- Anno Domini (Abacus, 1998; in Italia dV Giochi): 336-340 carte per set, molti set, bluff e sfida.
- Wits & Wagers (oltre 3 milioni secondo un negozio) e Smart10 (oltre 1 milione e 18 lingue secondo l'editore): quiz in cui tutti rispondono insieme.
- Prima o Dopo (Treccani, 2025): 210 domande sugli anni 1925-2024, versione digitale per le scuole, edizione promozionale con commerciale annunciata. È il concorrente più vicino per pubblico e tema.
- Mercato italiano: giocattoli +6% a valore nel 2025 (ItaliaOggi); giochi da tavolo tra le categorie centrali; adolescenti e adulti comprano di più (Circana); circa il 30% dei giocattoli del primo semestre 2025 era su licenza (Assogiocattoli). Nessun dato trovato su vendite per titolo in Italia, costi di produzione e crowdfunding.

**Elementi di successo.** Sette caratteristiche su dieci piene (spiegabile in un minuto, non serve l'anno esatto, tutti giocano ogni carta, turno breve, si impara, carte che si correggono da sole, linea espandibile), tre parziali (partita di 15-20 minuti, tensione a ogni carta, prezzo 15-20 €). Mancano un gancio emotivo (Hitster ha la musica), un marchio e un bilanciamento provato.

**Dati sui due mazzi (220 + 220 carte).**
- Epoche Base 39/38/39/38/40/26, Storia 2 39/41/40/38/37/25 (Antichità, Medioevo, Età moderna, Ottocento, Novecento, Dal 2000). Livelli 1/2/3: Base 29/169/22, Storia 2 24/142/54. Carte dopo il 1800: 204 su 440 (46%).
- Area geografica (stima ±5 punti, liste a mano): Italia e Roma antica 35%, resto d'Europa 41%, fuori Europa e globale 25%.
- Donne protagoniste: 12 carte su 440 (2,7%). 66 anni in comune tra i due mazzi, 374 anni distinti su 440 carte.
- Punti deboli: Antichità e Medioevo quasi sempre facili (distanza mediana dalla carta più vicina 1062 e 418 anni; solo 2% e 4% di carte tese); carta 320 doppione della 173 (Versailles 1682); Galileo tre volte (49, 57, 58) e Napoleone cinque; Storia 2 con 54 carte di livello 3 contro 22; storia extraeuropea antica quasi assente; «Dal 2000» con 51 carte su 26 anni nei due mazzi insieme.

**Rischio principale: l'epoca basta.** Modello: errore di stima uniforme entro ±N anni, finestra di tre carte, estrazioni casuali. Chi sa solo l'epoca piazza giusto l'88-89% delle carte (caso 25%); ±400 anni 69%, ±200 78%, ±100 87%, ±50 92%, ±25 96%. Con quattro giocatori alla pari (±100) ognuno vince il 25%, la partita dura in media 11,9 turni e nel 58% dei casi si arriva al pareggio a 7 monete con turni supplementari. Un esperto (±25) contro ±100/±250/±600 vince l'82%; un ±50 contro ±100/±150/±900 il 64%. Finestre da 4, 5 o 6 carte non aiutano (epoca sola: 85%, 82%, 79%).

**Correzioni da mettere alla prova (nessuna decisa).**
1. Pescare nella stessa epoca di una carta della finestra (simboli già presenti, D23): epoca sola 56%, ±100 anni 64%, ±50 74%, ±25 83%; pareggi a 7 dal 58% al 31%, partita da 11,9 a 10,3 turni; esperto 84%.
2. Spareggio con l'anno scritto: pareggio a 7 risolto da una carta in più, vince il più vicino; elimina i turni supplementari.
3. Puntata (D7) come regola base, da confrontare con il gioco senza.

**Ritocchi proposti alle carte (da fare dopo i playtest):** sostituire la 320; ridurre Galileo e Napoleone; almeno 20-30 carte con protagoniste donne; circa 15 carte extraeuropee per Antichità e Medioevo; segnare Storia 2 «per esperti» o ribilanciare i livelli. Circa 45 sostituzioni, ciascuna con fonte verificata (D16), anni distinti e lettere bilanciate (D18).

**Soglie di riuscita proposte per il playtest (da confermare):** partita tra 12 e 20 minuti; meno di 1 partita su 6 con pareggio; nessun giocatore con più del 60% di vittorie a parità di gruppo. Cinque gruppi: famiglia con ragazzi di 10-14 anni, amici adulti, esperti di storia, insegnanti, serata con 5-6 giocatori; tre partite per variante.

**Perché.** Stampare 440 carte prima di sapere se la regola produce partite tese e brevi significherebbe rischiare di rifarle. Le simulazioni usano un modello semplice (errore uniforme, nessuna conoscenza reale) e indicano la direzione del problema, non la sua misura: la misura la danno i playtest.

**Limiti della ricerca.** Cifre di vendita da comunicati, schede di negozi o editori, non verificate in modo indipendente; solo il comunicato Jumbo è stato aperto per intero. Mancano vendite di Timeline e Anno Domini, prezzi italiani di Hitster, dati su crowdfunding e distribuzione italiana.

## D27 · Regola a capitoli e nuovi confini delle epoche: l'ultima epoca è «Dal 1970» (dado e punti provvisori superati da D32)

**Decisione.**
- La regola da provare nei playtest come regola normale è **a capitoli**: le carte stanno nella scatola in sei pile, una per epoca; per 3 turni finestra e fatti da piazzare vengono dalla stessa epoca, poi si cambia epoca (scelta con un dado a sei facce, provvisorio). Il turno (Leggi, Scegli, Gira, Sposta) e il punteggio restano quelli di D3 e D4. Il pareggio a 7 monete si risolve con lo spareggio dell'anno scritto: il Lettore legge un fatto della pila del capitolo e vince chi scrive l'anno più vicino. Le regole attuali, con il mazzo mescolato e la finestra mista, restano come «regola facile» per famiglie e bambini. Proposta da Claude e accolta da Giovanni il 18 dicembre 2026; il regolamento si riscrive dopo aver deciso i punti provvisori.
- Il mazzo resta uno solo con carte di tutte le epoche (scelta di Giovanni): i capitoli cambiano solo come si pescano le carte.
- Nuovi confini delle epoche (ipotesi 1, scelta da Giovanni il 18 dicembre 2026): Antichità fino al 476, Medioevo 477–1452, Età moderna 1453–1799, Ottocento 1800–1900, **Novecento 1901–1969**, **«Dal 1970» dal 1970 in poi** (nome provvisorio). Sostituisce l'ultima parte della regola di D23 (Novecento fino al 1999, «Dal 2000»).

**Perché la regola a capitoli.** Con la finestra mista chi conosce solo l'epoca di un fatto lo piazza giusto l'84-89% delle volte, tutti segnano quasi a ogni turno e la partita si decide al pareggio (D26). Simulazioni del 18 dicembre 2026 (modello: errore proporzionale alla distanza da oggi, 4 giocatori, vittoria a 7):

| Variante | Chi sa solo l'epoca indovina | Turni per partita | Partite con pareggio a 7 |
| --- | --- | --- | --- |
| Regole attuali | 84% | 25,5 | 85% |
| Il Lettore pesca finché l'epoca coincide con una carta della finestra | 60% | 9,4 (14 carte pescate a turno) | 47% |
| Il Lettore pesca 3 carte e legge quella di un'epoca nella finestra | 69% | 14,1 | 69% |
| Nessuna moneta se indovinano tutti | 84% | 74 | 14% |
| Mazzo solo dal 1800 | 58% | 13,7 | 67% |
| A capitoli | 38% | 8,6 | 32% |

Con giocatori di livello diverso l'esperto vince il 70% delle partite a capitoli: la conoscenza conta, ma non basta sapere l'epoca. Le cifre indicano la direzione, non la misura; la danno i playtest.

**Lati negativi accettati.** Preparazione più lunga (sei pile, scatola con sei scomparti); una regola in più; fortuna del capitolo (in 8-9 turni escono circa tre epoche); si perdono i confronti tra epoche lontane; i giocatori deboli indovinano il 40-60% (per loro c'è la regola facile).

**Perché i nuovi confini.** Con il dado ogni epoca esce con la stessa frequenza, quindi le pile devono avere circa lo stesso numero di carte: la pila più piccola decide quando le carte si ripetono (con 26 carte dopo circa 9 partite, con 39 dopo circa 13). Con anni tutti diversi in ogni mazzo (D16) «Dal 2000» non può superare 26-27 carte. Ipotesi valutate:
- ultima epoca dal 1980: 38 anni, appena sufficienti per 37 carte, nessun margine;
- confini storici (1789, 1914, 1980): Novecento svuotato (34 e 30 carte), Ottocento gonfiato (44 e 46), nomi non più coerenti con i secoli;
- **ultima epoca dal 1970**: 57 anni, margine per 37 carte e per gli anni futuri; le altre epoche non cambiano.

**Fatto il 18 dicembre 2026.**
- Generatore (`genera_carte.py`) e app: nuova epoca «Dal 1970» (colore e simbolo dello smartphone per ora); i nomi vecchi «Dal 2000» nei JSON valgono come «Dal 1970». Nuovo controllo: se l'epoca scritta nel JSON non corrisponde all'anno, generatore e app lo segnalano.
- Epoche ricalcolate dai nuovi confini in `prototipo_finestra.json` (28 carte in «Dal 1970»: 26 ex «Dal 2000» e 2 ex Novecento, cioè Muro di Berlino 1989 e Harry Potter 1997), in `mazzo_storia_2.json` (25) e nei tre `millesimo_bilanciato_*` (50, 50, 55). I file originali `millesimo_carte_*` non sono stati toccati.
- Distribuzione: base Antichità 39, Medioevo 38, Età moderna 39, Ottocento 38, Novecento 38, Dal 1970 28; Storia 2 39, 41, 40, 38, 37, 25.

**Da fare.**
- Tra il 1970 e il 1999 i due mazzi hanno solo 2 carte su 440 e i fatti di riserva ne hanno 4: servono fatti nuovi. Per avere circa 37 carte per epoca, «Dal 1970» ha bisogno di circa 8-9 carte in più nel base e 11-12 in Storia 2, e altrettante escono dalle epoche più piene. Le sostituzioni si fanno insieme ai ritocchi di D26 (doppione 320, Galileo, Napoleone, donne, storia extraeuropea), seguendo la griglia del metodo (epoca, tema, area, protagonista, livello) ancora da scrivere.
- Scegliere nome e simbolo definitivi dell'ultima epoca (lo smartphone rappresenta poco gli anni '70-'90; D20).
- Decidere nel playtest: come si sceglie l'epoca (dado o scelta a turno), quanto dura un capitolo (3 turni o un giro di Lettori), spareggio scritto o a voce. Poi riscrivere il regolamento.

## D28 · Simbolo «computer» per «Dal 1970» e nove carte nuove per il mazzo base

**Decisione.**
- Il simbolo di «Dal 1970» è un **computer** (monitor con piede), al posto dello smartphone, su richiesta di Giovanni (18 dicembre 2026). Rappresenta tutto il periodo, dai personal computer degli anni '70-'80 a oggi, ha lo stesso tratto degli altri cinque simboli (D20) e si legge anche a 3,6 mm. Alternative disegnate e scartate: computer con tastiera (la tastiera si perde a 3,6 mm), portatile (meno adatto agli anni '70-'80), microchip (i piedini si impastano piccoli), satellite (troppo sottile), floppy disk (poco riconoscibile per i ragazzi).
- Nove carte nuove per «Dal 1970» nel mazzo base, tutte tra il 1975 e il 1992, in `generatore/nuove_dal1970_base.json` (numerate 1001-1009 finché non entrano nel mazzo), tutte con fonte verificata (8 Treccani, 1 NASA) e anni non presenti nel mazzo base: caduta di Saigon 1975 (voce Vietnam); nascita di Louise Brown con la fecondazione in vitro 1978 (voce Edwards); Margaret Thatcher primo ministro 1979; l'Italia di Bearzot vince la Coppa del mondo 1982 (voce Bearzot); Sally Ride prima donna statunitense nello spazio 1983 (NASA); Nobel a Rita Levi-Montalcini 1986; Mandela liberato 1990; dissoluzione dell'URSS 1991 (voci URSS e Gorbačëv); Trattato di Maastricht 1992. Quattro hanno una donna come protagonista. Lettere A 3, B 2, C 2, D 2.
- Testi allineati alle fonti: Thatcher senza «prima donna» (la voce non lo dice); Mandela senza «27 anni» (la voce non dà l'anno dell'arresto); Italia 1982 senza «in Spagna» (la voce Bearzot non nomina il paese). Scartati perché la fonte non dava l'anno: microprocessore Intel 1971 (Treccani: «all'inizio degli anni 1970»). Scartati per anni già usati nel mazzo base: pecora Dolly (1997, come Harry Potter).

**Carte che escono** (confermate da Giovanni il 18 dicembre 2026): con le nove nuove ogni epoca va a 36-37 carte (Antichità 37, Medioevo 37, Età moderna 37, Ottocento 36, Novecento 36, Dal 1970 37). Escono soggetti ripetuti: 125 nascita di Alessandro Magno e 14 seconda guerra dacica di Traiano (Antichità); 141 morte di Maometto (Medioevo); 57 Galileo osserva il cielo con il telescopio, 1609, quasi doppione della 49, e 43 Dieta di Worms, secondo Lutero (Età moderna); 180 morte di Napoleone e 188 accordi di Plombières (Ottocento); 78 morte di Verdi e 90 incendio del Reichstag, stesso anno e tema di Hitler cancelliere in Storia 2 (Novecento). Le carte nuove prendono i loro numeri; poi si ribilanciano le lettere del mazzo (D18).

**Fatto il 18 dicembre 2026.** Le nove carte nuove sono in `prototipo_finestra.json` con i numeri delle carte uscite (14 Saigon, 43 Louise Brown, 57 Thatcher, 78 Italia 1982, 90 Sally Ride, 125 Levi-Montalcini, 141 Mandela, 180 URSS, 188 Maastricht); il file `nuove_dal1970_base.json` è stato tolto. Mazzo base: 220 carte, 220 anni diversi, 220 fonti verificate; Antichità 37, Medioevo 37, Età moderna 37, Ottocento 36, Novecento 36, Dal 1970 37; lettere A–D 55 ciascuna (una carta spostata da `bilancia_lettere.py`); livelli 32 / 168 / 20; nessun errore nei controlli dell'app.

## D29 · Storia 2: dodici carte «Dal 1970» al posto di dodici carte delle epoche più piene

**Decisione.** Su richiesta di Giovanni (18 dicembre 2026) in `mazzo_storia_2.json` dodici carte nuove dell'epoca «Dal 1970», tutte tra il 1974 e il 1998, hanno preso il posto di dodici carte delle epoche più piene, con gli stessi numeri. Tutte con fonte verificata (11 Treccani, 1 CERN), anni non presenti in Storia 2, eventi non presenti nel mazzo base.

| Numero | Esce | Entra | Fonte |
| --- | --- | --- | --- |
| 236 | Legge Ortensia (287 a.C.) | Rivoluzione dei garofani in Portogallo (1974) | Treccani, Portogallo |
| 241 | Mario sconfigge i Teutoni ad Aquae Sextiae (102 a.C.) | La NASA lancia le sonde Voyager (1977) | Treccani, Voyager |
| 269 | Ugo Capeto re di Francia (987) | Elezione di Giovanni Paolo II (1978) | Treccani, Giovanni Paolo II |
| 272 | Domesday Book (1086) | Nilde Iotti presidente della Camera (1979) | Treccani, Iotti |
| 286 | Battaglia della Meloria (1284) | Nasce Solidarność (1980) | Treccani, Solidarność |
| 296 | Jacquerie (1358) | Apple lancia il Macintosh (1984) | Treccani, Apple |
| 317 | Luigi XIV re a quattro anni (1643) | Gorbačëv segretario generale del PCUS (1985) | Treccani, Gorbačëv |
| 320 | Luigi XIV trasferisce la corte a Versailles (1682, doppione della 173 del base) | Benazir Bhutto primo ministro del Pakistan (1988) | Treccani, Bhutto |
| 324 | Atto di Unione tra Inghilterra e Scozia (1707) | Prima proposta del World Wide Web al CERN (1989) | CERN, A short history of the Web |
| 342 | Il Clermont di Fulton (1807) | Nobel per la pace a Aung San Suu Kyi (1991) | Treccani, Aung San Suu Kyi |
| 372 | Affare Dreyfus (1894) | Nobel per la letteratura a Wisława Szymborska (1996) | Treccani, Szymborska |
| 414 | Rivoluzione culturale di Mao (1966; Mao era in due carte) | Page e Brin fondano Google (1998) | Treccani, Google |

**Perché queste uscite.** Undici erano di livello 3 e poco note (Storia 2 era il mazzo più difficile, D26), una era il doppione di Versailles (D26) e una ripeteva Mao. Restano le carte extraeuropee e quelle con donne protagoniste delle epoche antiche e medievali.

**Risultato.** 220 carte, 220 anni diversi, 220 fonti verificate; Antichità 37, Medioevo 37, Età moderna 37, Ottocento 36, Novecento 36, Dal 1970 37 (come il mazzo base); livelli 27 / 148 / 45 (prima 24 / 142 / 54); lettere A–D 55 ciascuna (7 carte spostate da `bilancia_lettere.py`); nessun errore nei controlli dell'app. Quattro carte nuove hanno una donna come protagonista (Iotti, Bhutto, Suu Kyi, Szymborska).

## D30 · Nuovo logo: l'anello delle epoche e la Finestra, in due versioni

**Decisione.** Il segno di Millesimo resta un cerchio (scelto da Giovanni il 21 dicembre 2026), ma al centro i quattro punti diventano la Finestra:
- **versione normale** (diametro da 10 mm in su: scatola, regolamento, plancia, tessere): l'anello delle sei epoche nei loro colori e, al centro, tre carte in fila con una carta ocra inclinata che scende nello spazio tra la seconda e la terza;
- **versione piccola** (sotto i 10 mm: dorso, angolo delle carte, icone): anello più spesso, quattro carte dritte in fila, la terza ocra e un po' sollevata.

In `materiali_finestra.py` la funzione `logo()` sceglie da sola la versione in base alla misura (si può forzare con `piccolo=True/False`). Oggi il logo si stampa a 10 mm (plancia), 13 mm (retro delle tessere) e 18 mm (regolamento), quindi sempre nella versione normale.

**Perché.**
- Il logo mostra la mossa del gioco (la carta che va al suo posto) e richiama il sottotitolo «Ogni anno al suo posto».
- Il cerchio tiene il legame con il nome e con le monete (D4, D10).
- Allontana il segno dagli spicchi colorati di Trivial Pursuit, che il cerchio a sei archi con quattro punti poteva ricordare.

**Alternative valutate e scartate.**
- Esagono (a sei lati o pieno): sei lati per sei epoche e legame con il dado dei capitoli, ma perde la moneta, è un'immagine molto usata nei giochi di strategia (Catan), la versione piena sembra un cubo o un dado e non toglie il richiamo a Trivial Pursuit.
- Zigrinatura (bordo di moneta a 72 tacche colorate), Conio (zigrinatura con la Finestra), Spirale delle epoche: eleganti, ma meno leggibili sotto i 6 mm (la spirale sembra un cerchio rotto).
- Sei anelli intrecciati: troppo simili ai cerchi olimpici.
- Finestra con tre barre verticali: non si capiva che fossero carte (osservazione di Giovanni); sostituite da tre rettangoli verticali con angoli arrotondati.

**Da fare.** Prova di stampa (`prova_stampa_logo.pdf`, tutte le misure da 3 a 30 mm su fondo chiaro e scuro) e controllo alla distanza di gioco. Valutare con il consulente di marchi (D22) il deposito del segno insieme al nome.

## D31 · Lettere e numeri dentro cerchi e tessere: centrati in orizzontale e in verticale

**Decisione.** Regola grafica chiesta da Giovanni il 21 dicembre 2026: ogni lettera o numero dentro un cerchio (o dentro una tessera) è centrato in orizzontale e in verticale sulla forma. Vale per tutta la grafica generata, oggi e in futuro.

**Come.** Nuova funzione `T_centro()` in `genera_carte.py`: legge i contorni reali dei glifi dal file del font (con fontTools) e mette al centro della forma l'inchiostro della scritta, non la linea di base né la larghezza tipografica. Se fontTools manca usa l'altezza delle maiuscole del font (meno preciso). Applicata a: cerchi A–D della plancia e scritte «1ª/2ª/3ª carta»; tessere A–D; numeri dei quattro passi nel promemoria della plancia e nel regolamento; cerchi A–D e anni senza suffisso nell'esempio del regolamento; lettere delle opzioni e della risposta nella vecchia modalità A–D delle carte. `fonttools` aggiunto ai requisiti (`generatore/requirements.txt`, che conteneva per errore la riga «pip install reportlab», e `app/requirements.txt`).

**Perché.** Con la linea di base calcolata a occhio le lettere risultavano un po' basse nei cerchi della plancia; con la scritta centrata sull'inchiostro il risultato è corretto per ogni font e ogni misura.

## D32 · Sei carte epoca per scegliere l'epoca del capitolo

**Decisione.** Confermata da Giovanni il 25 dicembre 2026; chiude i punti lasciati provvisori da D27.
- L'epoca di ogni capitolo la decidono **sei carte epoca**, una per epoca, mescolate coperte: a ogni capitolo se ne gira una. Quelle girate restano scoperte, quindi un'epoca non si ripete finché non sono uscite tutte e sei; poi si rimescolano. Niente dado.
- Un capitolo dura **3 turni**. Il Lettore cambia a ogni turno, come in D3.
- Si vince a **7 monete in qualunque numero di giocatori** (prima 6 in 5 o 6, D4).
- Spareggio: un altro fatto della stessa epoca, i giocatori pari **scrivono** l'anno e vince il più vicino. Servono carta e penna.
- Le carte tolte dalla finestra si posano accanto alla carta epoca: quando sono due, il prossimo è l'ultimo turno del capitolo. A fine capitolo tutte le carte usate tornano in fondo alla loro pila.
- La regola facile (mazzo unico, senza capitoli) resta per le famiglie.

**Perché.** Simulazione del 25 dicembre 2026 (`strumenti/simulazione_lettore.py`, 20.000 partite per caso, mazzo base; ogni giocatore è più forte in un'epoca e, se può, la sceglie). Lo scarto è la differenza in punti percentuali tra il posto che vince di più e quello che vince di meno; circa un punto è rumore statistico.

| Giocatori | Sceglie il Lettore, che cambia a ogni turno (capitoli da 3) | Sceglie il Lettore, fisso per il capitolo (capitoli da 3) | Sceglie il Lettore, fisso (capitoli da 2, 7 monete) | Epoca a caso senza ripetizioni (capitoli da 3, 7 monete) |
| --- | --- | --- | --- | --- |
| 2 | 0,8 | 0,8 | 0,4 | 0,0 |
| 3 | 8,5 | 0,7 | 0,3 | 1,1 |
| 4 | 7,3 | 5,7 | 2,9 | 0,3 |
| 5 | 11,7 | 12,0 | 2,6 | 0,7 |
| 6 | 10,2 | 10,1 | 3,1 | 0,7 |

- Con l'epoca a caso nessun posto è avvantaggiato e nessuno perde tempo a decidere.
- Con il Lettore che sceglie e cambia a ogni turno, in 3 giocatori sceglierebbe sempre lo stesso (turni 1, 4 e 7).
- Con 7 monete per tutti sparisce un'eccezione e in 5-6 giocatori i pareggi calano un po' (dal 46% al 41% in 5, dal 53% al 47% in 6).

**Alternative scartate.**
- Dado a sei facce: stesso risultato, ma bisogna ritirare se esce un'epoca già giocata e ricordare quali sono uscite; Giovanni preferiva evitare i dadi.
- Sceglie il Lettore, oppure chi ha meno monete: più coinvolgente ma meno equo.

**Lati negativi accettati.** Sei carte in più nella scatola. I giocatori non scelgono l'epoca: al Lettore resta la scelta della carta da togliere. I pareggi a 7 restano frequenti nel modello (22-47% secondo il numero di giocatori), sopra la soglia di D26 (meno di 1 su 6): lo spareggio li chiude con una carta, ma nel playtest va visto se dà fastidio.

**Fatto il 25 dicembre 2026.**
- `materiali_finestra.py` produce anche `carte_epoca.pdf` (fronte/retro, 63 × 88 mm come le altre). Fronte: pannello nel colore dell'epoca su bordo avorio, simbolo grande (D20, D28), nome e anni. Retro blu con il logo (D30), uguale per tutte per non rivelare l'epoca.
- Regolamento riscritto, sempre in una pagina A4, in `docs/regole-la-finestra.md` e nel PDF; promemoria della plancia, README e Uso.txt aggiornati. Nuovo esempio, tutto nel Novecento: finestra 1912 – 1945 – 1961, fatto «Walt Disney crea Topolino» (1928), solo Anna indovina e prende 2 monete, il Lettore toglie il 1961.
- Corretto lo schema della finestra nel regolamento: la terza carta e il cerchio D uscivano dal riquadro.

**Da guardare nel playtest.** Le pile stanno con il fatto in alto, quindi il primo fatto di ogni pila si può leggere prima del suo turno: se qualcuno ne approfitta, si coprono le pile.

## D33 · I PDF del mazzo di prova stanno nel repository, in `stampa/`

**Decisione.** Su richiesta di Giovanni (25 dicembre 2026) la cartella `stampa/` del repository contiene i PDF pronti per il playtest: `carte_finestra.pdf` (220 carte del mazzo base, 50 pagine fronte/retro), `carte_epoca.pdf`, `tessere_monete.pdf`, `plancia_A3.pdf`, `plancia_2xA4.pdf`, `regolamento.pdf` e `prova_stampa_logo.pdf` (D30). Sostituisce la scelta del 17 dicembre 2026 di non tenere PDF nel repository.

**Regola di lavoro.** Quando cambiano carte, regole o grafica i PDF si rigenerano nello stesso commit, con i due comandi scritti nel README. Il motivo per cui i vecchi PDF erano stati cancellati era proprio che non corrispondevano più alle carte. `prova_stampa_logo.pdf` non è prodotto dai due comandi: si rifà solo se cambia il logo.

**Perché.** Con le regole di D32 il prototipo è completo e si può giocare: chi apre il repository trova subito che cosa stampare.

---

## Questioni aperte

- [ ] Playtest su 5 gruppi con la regola a capitoli e le carte epoca (D27, D32) e con la regola facile, con le soglie di D26: secondi per turno, minuti per partita, pareggi e spareggi, chi vince, risposte giuste per epoca, se il Lettore stringe troppo la finestra (D5), se qualcuno legge in anticipo i fatti in cima alle pile (D32).
- [x] Scelta dell'epoca, durata del capitolo e forma dello spareggio; regolamento riscritto: fatto il 25 dicembre 2026 (D32).
- [ ] Scrivere il metodo per la scelta delle carte (griglia per epoca, tema, area, protagonista, livello, con quote) e cercare i fatti nuovi per «Dal 1970», soprattutto 1970–1999 (D27).
- [ ] Nome definitivo dell'ultima epoca «Dal 1970» (D27); simbolo scelto: computer (D28).
- [x] Nove carte nuove «Dal 1970» nel mazzo base al posto di nove soggetti ripetuti: fatto il 18 dicembre 2026 (D28).
- [x] Carte «Dal 1970» per Storia 2: fatto il 18 dicembre 2026, 12 carte nuove al posto di 12 delle epoche più piene (D29).
- [ ] Ritoccare circa 45 carte (D26): carta 320 doppione della 173, Galileo e Napoleone, donne, storia extraeuropea antica e medievale, livelli di Storia 2.
- [ ] Raccogliere dati mancanti prima di fissare prezzo e tiratura (D26): vendite di Timeline e Anno Domini, prezzi italiani di Hitster, costi di produzione, crowdfunding, distribuzione italiana.
- [ ] Confermare l'età in scatola (D9).
- [x] Portare il mazzo del prototipo a 220 carte (D21): fatto il 17 dicembre 2026, 100 carte nuove con fonte verificata, anni tutti diversi e lettere A–D bilanciate.
- [x] Verificare le fonti delle 220 carte di `mazzo_storia_2.json` (D24, regole di D16) e controllare la carta 439 (Giubileo): fatto il 17 dicembre 2026 (D25).
- [ ] Scegliere il nome del secondo mazzo (ora provvisorio «Storia 2») e fare il terzo mazzo da 220 con i temi delicati ammessi (D25): scelta dei fatti, carte nuove per «Dal 2000», verifica delle fonti.
- [ ] Verificare il marchio «Millesimo» per giochi e giocattoli su UIBM ed EUIPO (D22): prima ricerca fatta su TMview il 17 dicembre 2026, restano da confermare sui registri ufficiali i due marchi italiani identici (classi 9/36 del 2019 e 16/35/36/38/41/42 del 1993).
- [x] Incoerenza nei dati: «Olimpiadi di Sydney» (2000) è classificata «Dal 2000», mentre il generatore assegna il 2000 al Novecento: risolta il 17 dicembre 2026 con la regola delle epoche di D23 (il 2000 sta in «Dal 2000»); corrette anche altre 4 epoche sbagliate nel prototipo.
- [x] Date sbagliate nel futuro nelle opzioni (carta 107 e altre 3 nei file da 300): tolte il 17 dicembre 2026 (D23).
- [ ] Carte campione definitive e commissione delle sei incisioni.
- [ ] Prova di stampa del nuovo logo a tutte le misure (D30).
- [x] Trovare e verificare una fonte autorevole per ogni carta del prototipo (D16): fatte 220 su 220 il 17 dicembre 2026; restano da verificare i fatti dei tre file da 300 che non sono entrati nel mazzo.
- [ ] Controllare le curiosità delle carte con una fonte autorevole (D16).
- [x] Ribilanciare le lettere delle risposte giuste (D18): fatto il 17 dicembre 2026 su prototipo e 900 fatti; da ripetere a ogni nuova carta con `bilancia_lettere.py`.
- [x] PDF di stampa del mazzo di prova: generati il 25 dicembre 2026 in `stampa/` (D33); da rigenerare a ogni modifica di carte, regole o grafica. I cinque PDF vecchi sono stati cancellati dal repository il 17 dicembre 2026, su richiesta di Giovanni, perché non riflettevano i testi cambiati e le carte sostituite.
- [x] Anni uguali nel prototipo: nove coppie risolte il 17 dicembre 2026 sostituendo una carta per coppia (vedi «Terza tornata»). Da ricontrollare ogni volta che si cambia o si aggiunge una carta.
