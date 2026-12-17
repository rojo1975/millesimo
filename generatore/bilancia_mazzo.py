# -*- coding: utf-8 -*-
"""
Bilancia il mazzo Millesimo a 150 carte per categoria e produce
3 nuovi file da 300 carte (50 per categoria per file).

- Aggiunge 78 nuove carte (Antichita +23, Medioevo +8, Dal 2000 +47)
- Rimuove l'eccesso di Eta moderna (-14) e Novecento (-64), ripartito
  equamente tra i 3 file originali (prima i numeri piu alti)
- Ridistribuisce le 900 carte risultanti in 3 file rineumberati 1-900
"""
import json
import os
import re
import sys

DIR = os.path.dirname(os.path.abspath(__file__))
ORIG_FILES = [
    "millesimo_carte_1_300.json",
    "millesimo_carte_301_600.json",
    "millesimo_carte_601_900.json",
]
OUT_FILES = [
    ("millesimo_bilanciato_1_300.json", 0),
    ("millesimo_bilanciato_301_600.json", 300),
    ("millesimo_bilanciato_601_900.json", 600),
]
CATEGORIES = ["Antichità", "Medioevo", "Età moderna", "Ottocento", "Novecento", "Dal 2000"]
PER_CATEGORY = 150


def year_key(y):
    """Chiave di ordinamento cronologico: '612 a.C.' prima di '48 a.C.' prima di '8' prima di '14'."""
    m = re.match(r"^(\d+)\s*a\.C\.$", y.strip())
    if m:
        return (0, -int(m.group(1)))
    return (1, int(y.strip()))


def build_card(numero, epoca, titolo, anno, distrattori, curiosita, livello, delicato):
    opzioni = sorted([anno] + distrattori, key=year_key)
    idx = opzioni.index(anno)
    return {
        "numero": numero,
        "epoca": epoca,
        "titolo": titolo,
        "opzioni": opzioni,
        "corretta": chr(ord("A") + idx),
        "curiosita": curiosita,
        "livello": livello,
        "delicato": delicato,
    }


def A(epoca, titolo, anno, distrattori, curiosita, livello=2, delicato=False):
    return (epoca, titolo, anno, distrattori, curiosita, livello, delicato)


# ---------------------------------------------------------------------------
# 78 nuove carte (anno corretto + 3 distrattori)
# ---------------------------------------------------------------------------
NEW_CARDS = [
    # --- Antichità (23) ---
    A("Antichità", "Caduta di Ninive: Babilonesi e Medi distruggono la capitale dell'impero assiro",
      "612 a.C.", ["589 a.C.", "573 a.C.", "539 a.C."],
      "con la caduta di Ninive l'impero assiro crollò in pochi anni: i suoi territori furono spartiti tra Babilonesi e Medi.", 2),
    A("Antichità", "Tradizionale fondazione di Marsiglia (Massalia) da parte di coloni greci di Focea",
      "600 a.C.", ["653 a.C.", "561 a.C.", "546 a.C."],
      "i Focesi erano navigatori celebri: da Massalia i Greci esplorarono la Gallia e le coste atlantiche.", 2),
    A("Antichità", "Talete di Mileto predice un'eclissi solare durante la battaglia tra Medi e Lidii",
      "585 a.C.", ["610 a.C.", "607 a.C.", "546 a.C."],
      "secondo Erodoto l'eclissi interruppe la battaglia sul fiume Halys: i due eserciti, spaventati, firmarono la pace.", 3),
    A("Antichità", "Pace di Nicia tra Atene e Sparta: tregua nella guerra del Peloponneso",
      "421 a.C.", ["433 a.C.", "427 a.C.", "415 a.C."],
      "la tregua durò poco: pochi anni dopo Atene lanciò la disastrosa spedizione in Sicilia.", 2),
    A("Antichità", "Parte da Atene la disastrosa spedizione in Sicilia",
      "415 a.C.", ["413 a.C.", "411 a.C.", "405 a.C."],
      "l'armata ateniese fu annientata a Siracusa: fu il colpo decisivo alla potenza di Atene nella guerra del Peloponneso.", 2),
    A("Antichità", "Caduta dei Trenta tiranni e ripristino della democrazia ad Atene",
      "403 a.C.", ["411 a.C.", "395 a.C.", "394 a.C."],
      "il regime oligarchico imposto da Sparta cadde in meno di un anno grazie ai democratici tornati dall'esilio.", 3),
    A("Antichità", "Battaglia di Cunassa e impresa dei Diecimila mercenari greci",
      "401 a.C.", ["412 a.C.", "405 a.C.", "394 a.C."],
      "la ritirata narrata da Senofonte nell'Anabasi dimostrò quanto fossero forti i mercenari greci contro l'Impero persiano.", 3),
    A("Antichità", "Fondazione di Alessandria d'Egitto da parte di Alessandro Magno",
      "331 a.C.", ["334 a.C.", "333 a.C.", "326 a.C."],
      "sotto i Tolomei la città divenne la capitale culturale del Mediterraneo, con la celebre Biblioteca e il Mouseion.", 2),
    A("Antichità", "Epicuro fonda la sua scuola filosofica, il «Giardino», ad Atene",
      "306 a.C.", ["300 a.C.", "288 a.C.", "281 a.C."],
      "nel Giardino si insegnava che il bene supremo è la serenità dell'anima, non il lusso come nell'immagine popolare dell'epicureismo.", 3),
    A("Antichità", "Battaglia del Metauro: i Romani sconfiggono Asdrubale, fratello di Annibale",
      "207 a.C.", ["216 a.C.", "202 a.C.", "197 a.C."],
      "Asdrubale portava in Italia i rinforzi per Annibale: la sua sconfitta chiuse ogni speranza dei Cartaginesi di vincere la guerra.", 2),
    A("Antichità", "Battaglia di Vercellae: Mario distrugge i Cimbri",
      "101 a.C.", ["113 a.C.", "105 a.C.", "90 a.C."],
      "insieme alla vittoria di Aquae Sextiae dell'anno prima, chiuse definitivamente la minaccia di Cimbri e Teutoni sull'Italia.", 2),
    A("Antichità", "Congiura di Catilina scoperta e repressa a Roma",
      "63 a.C.", ["66 a.C.", "65 a.C.", "60 a.C."],
      "Cicerone la sventò con le sue Catilinarie: i cospiratori furono giustiziati senza processo e quel gesto gli costò poi l'esilio.", 1),
    A("Antichità", "Morte di Crasso a Carre contro i Parti: si spezza il primo triumvirato",
      "53 a.C.", ["48 a.C.", "45 a.C.", "31 a.C."],
      "la disfatta e la perdita delle insegne romane resero inevitabile lo scontro finale tra Cesare e Pompeo.", 2),
    A("Antichità", "Incendio della Biblioteca di Alessandria durante la guerra di Cesare in Egitto",
      "48 a.C.", ["55 a.C.", "44 a.C.", "30 a.C."],
      "le cause e l'entità della distruzione sono ancora discusse: la biblioteca fu danneggiata più volte nel corso dei secoli.", 2),
    A("Antichità", "Morte del poeta Virgilio a Brindisi",
      "19 a.C.", ["29 a.C.", "23 a.C.", "14 a.C."],
      "l'Eneide era quasi finita: Virgilio chiese che il manoscritto incompiuto venisse bruciato, ma Augusto lo fece salvare e pubblicare.", 2),
    A("Antichità", "Esilio di Ovidio a Tomi, sul Mar Nero, per volontà di Augusto",
      "8", ["2 a.C.", "2", "4"],
      "il poeta non rivelò mai la vera causa: parlò solo di «carmen et error», un poema e un errore.", 3),
    A("Antichità", "Morte del filosofo Seneca, costretto al suicidio da Nerone",
      "65", ["68", "79", "81"],
      "accusato di aver partecipato alla congiura Pisoniana, morì aprendosi le vene secondo il modello di Socrate, come narra Tacito.", 2),
    A("Antichità", "Inizia la peste antonina, portata in Italia dalle legioni di ritorno dall'Oriente",
      "165", ["161", "180", "192"],
      "l'epidemia, forse il vaiolo, durò anni e indebolì l'Impero proprio quando aumentavano le pressioni sui confini.", 3),
    A("Antichità", "Adriano diventa imperatore dopo la morte di Traiano",
      "117", ["96", "106", "138"],
      "abbandonò le conquiste orientali di Traiano e rinforzò i confini: in Britannia fece costruire il famoso vallo che porta il suo nome.", 2),
    A("Antichità", "Assassinio dell'imperatore Commodo",
      "192", ["180", "184", "193"],
      "strangolato durante una congiura di palazzo, Commodo si era fatto celebrare come gladiatore ed «Ercole romano»; dopo di lui nel 193 si susseguirono cinque imperatori.", 2),
    A("Antichità", "Gaio Gracco viene eletto tribuno della plebe e amplia la riforma agraria",
      "123 a.C.", ["121 a.C.", "111 a.C.", "100 a.C."],
      "fratello minore di Tiberio Gracco, propose riforme ancora più ampie: la sua morte segnò l'inizio delle guerre civili romane.", 3),
    A("Antichità", "Tradizionale fondazione di Venezia da parte dei rifugiati fuggiti dalle invasioni",
      "421", ["410", "452", "476"],
      "secondo la leggenda la città nacque il 25 marzo: i profughi delle terre si stabilirono sulle isole della laguna.", 3),
    A("Antichità", "Morte di sant'Agostino durante l'assedio vandalico di Ippona",
      "430", ["410", "419", "439"],
      "morì mentre i Vandali assediavano la città: la sua opera «La città di Dio» era nata come risposta al sacco di Roma del 410.", 2),

    # --- Medioevo (8) ---
    A("Medioevo", "Viene fondato l'Ordine dei Templari a Gerusalemme",
      "1119", ["1099", "1100", "1118"],
      "nato per proteggere i pellegrini, l'ordine divenne ricchissimo finché Filippo IV il Bello non ne ottenne lo scioglimento nel 1312.", 2),
    A("Medioevo", "Inizia la crociata albigese contro i catari nel sud della Francia",
      "1209", ["1229", "1244", "1249"],
      "al massacro di Béziers è attribuita la frase «Ammazzate tutti, Dio riconoscerà i suoi», detta dal legato papale.", 3),
    A("Medioevo", "Battaglia della Kalka: i Mongoli sconfiggono per la prima volta i principi russi",
      "1223", ["1219", "1237", "1240"],
      "i principi russi, divisi dalle loro rivalità, furono travolti dall'esercito mongolo guidato da Jebe e Subedei.", 3),
    A("Medioevo", "Morte di Gengis Khan e divisione dell'Impero mongolo tra gli eredi",
      "1227", ["1206", "1215", "1241"],
      "l'impero lasciato dai suoi discendenti divenne il più vasto impero contiguo della storia.", 2),
    A("Medioevo", "Viene fondato il collegio della Sorbona a Parigi",
      "1257", ["1215", "1245", "1253"],
      "il teologo Robert de Sorbon creò un college per studenti poveri: la Sorbona divenne il cuore intellettuale del Medioevo europeo.", 3),
    A("Medioevo", "Simone de Montfort convoca il primo Parlamento inglese con i rappresentanti delle città",
      "1265", ["1295", "1305", "1327"],
      "nel 1295 il «Parlamento modello» di Edoardo I consolidò la formula con due rappresentanti per ogni borgo.", 3),
    A("Medioevo", "Ibn Battuta parte da Tangeri per il pellegrinaggio alla Mecca: iniziano i suoi grandi viaggi",
      "1325", ["1304", "1348", "1354"],
      "in trent'anni percorse circa 120 000 chilometri: la sua «Rihla» descrive quasi tutto il mondo islamico del XIV secolo.", 3),
    A("Medioevo", "Battaglia di Nicopoli: gli Ottomani sconfiggono la grande crociata cristiana",
      "1396", ["1389", "1391", "1402"],
      "la coalizione europea guidata dal re d'Ungheria Sigismondo fu travolta sulle rive del Danubio da Bayezid I.", 3),

    # --- Dal 2000 (47) ---
    A("Dal 2000", "Steve Jobs presenta il primo iPod",
      "2001", ["1999", "2000", "2003"],
      "«1000 canzoni in tasca»: lo slogan sintetizzò la rivoluzione della musica digitale lanciata da Apple.", 2),
    A("Dal 2000", "La navetta spaziale Columbia si disintegra al rientro in atmosfera",
      "2003", ["2004", "2005", "2011"],
      "il disastro, causato da un pezzo di schiuma staccatosi al lancio, contribuì alla decisione di ritirare le navette nel 2011.", 2),
    A("Dal 2000", "La grande diga delle Tre Gole sullo Yangtze inizia la prima fase di riempimento",
      "2003", ["1997", "2006", "2009"],
      "è la centrale elettrica più potente del mondo: la costruzione comportò lo spostamento di oltre un milione di persone.", 3),
    A("Dal 2000", "Viene attivato il Large Hadron Collider (LHC) del CERN",
      "2008", ["2006", "2007", "2010"],
      "fu proprio nell'LHC che, nel 2012, gli esperimenti ATLAS e CMS portarono alla scoperta del bosone di Higgs.", 2),
    A("Dal 2000", "Viene pubblicato il whitepaper di Bitcoin firmato dal misterioso Satoshi Nakamoto",
      "2008", ["2004", "2005", "2007"],
      "l'identità di Nakamoto è ancora sconosciuta: il primo blocco della blockchain fu minato nel gennaio 2009.", 3),
    A("Dal 2000", "L'OMS dichiara la pandemia di influenza H1N1, la «suina»",
      "2009", ["2010", "2011", "2014"],
      "fu la prima pandemia dichiarata dall'OMS da oltre quarant'anni, ma risultò meno letale del temuto.", 2),
    A("Dal 2000", "Viene lanciato Instagram",
      "2010", ["2008", "2012", "2016"],
      "in poco più di due mesi l'app superò il milione di utenti; nel 2012 Facebook la acquistò per circa un miliardo di dollari.", 2),
    A("Dal 2000", "La piattaforma petrolifera Deepwater Horizon esplode nel Golfo del Messico",
      "2010", ["2007", "2009", "2012"],
      "la fuoriuscita di petrolio, la più grande della storia marina degli Stati Uniti, durò 87 giorni prima di essere fermata.", 2),
    A("Dal 2000", "Si disputa in Sudafrica il primo Mondiale di calcio organizzato in Africa",
      "2010", ["2006", "2008", "2009"],
      "la Spagna vinse il titolo grazie al gol di Andrés Iniesta nei tempi supplementari contro i Paesi Bassi.", 1),
    A("Dal 2000", "I 33 minatori cileni vengono riportati in superficie dopo 69 giorni sottoterra",
      "2010", ["2011", "2015", "2018"],
      "il salvataggio fu seguito in diretta da oltre un miliardo di persone in tutto il mondo.", 2),
    A("Dal 2000", "Osama bin Laden viene ucciso dai Navy SEAL statunitensi a Abbottabad, in Pakistan",
      "2011", ["2009", "2013", "2015"],
      "l'operazione «Neptune Spear» fu autorizzata dal presidente Obama: il corpo del leader di al-Qaeda fu sepolto in mare.", 2, True),
    A("Dal 2000", "Matrimonio tra il principe William e Kate Middleton a Londra",
      "2011", ["2005", "2010", "2018"],
      "la cerimonia fu trasmessa in diretta da centinaia di milioni di spettatori e dichiarata giorno festivo nel Regno Unito.", 1),
    A("Dal 2000", "Muore Steve Jobs, cofondatore di Apple",
      "2011", ["2007", "2009", "2010"],
      "si era dimesso dalla guida di Apple pochi mesi prima: la presentazione dell'iPhone del 2007 era già entrata nella storia della tecnologia.", 1),
    A("Dal 2000", "La sonda Voyager 1 entra nello spazio interstellare",
      "2012", ["2013", "2015", "2019"],
      "lanciata nel 1977, è il manufatto umano più lontano dalla Terra: continua a trasmettere dati grazie ai suoi generatori a plutonio.", 3),
    A("Dal 2000", "Felix Baumgartner compie il salto dalla stratosfera",
      "2012", ["2010", "2014", "2019"],
      "si lanciò da quasi 39 chilometri di quota superando la velocità del suono in caduta libera, senza alcun veicolo.", 2),
    A("Dal 2000", "«Gangnam Style» diventa il primo video a superare un miliardo di visualizzazioni su YouTube",
      "2012", ["2010", "2011", "2014"],
      "nel 2014 il video di PSY mandò in tilt il contatore a 32 bit di YouTube, che dovette passare ai numeri a 64 bit.", 2),
    A("Dal 2000", "Muore Nelson Mandela, simbolo della lotta all'apartheid",
      "2013", ["2010", "2011", "2012"],
      "primo presidente nero del Sudafrica, dopo 27 anni di prigionia scelse la riconciliazione nazionale invece della vendetta.", 1),
    A("Dal 2000", "Edward Snowden rivela i programmi di sorveglianza di massa della NSA",
      "2013", ["2014", "2015", "2017"],
      "le rivelazioni sul programma Prism cambiarono il dibattito sulla privacy e favorirono la diffusione della messaggistica cifrata.", 2),
    A("Dal 2000", "Una meteora esplode sopra la città russa di Čeljabinsk",
      "2013", ["2011", "2016", "2019"],
      "l'onda d'urto ferì circa 1500 persone e danneggiò migliaia di edifici: fu l'evento di questo tipo più grande in un secolo.", 2),
    A("Dal 2000", "La Russia annette la penisola di Crimea",
      "2014", ["2012", "2013", "2016"],
      "l'annessione, mai riconosciuta dalla comunità internazionale, anticipò il conflitto russo-ucraino fino all'invasione del 2022.", 2, True),
    A("Dal 2000", "Si aprono le Olimpiadi invernali di Soči",
      "2014", ["2010", "2012", "2013"],
      "furono fino ad allora i Giochi invernali più costosi della storia, con una spesa stimata oltre i 50 miliardi di dollari.", 2),
    A("Dal 2000", "Il Brasile perde 1-7 contro la Germania nella semifinale del Mondiale di casa",
      "2014", ["2016", "2018", "2022"],
      "la «Mineirazo» restò la peggior sconfitta casalinga della storia dei Mondiali: la Germania vinse poi il titolo al Maracanã.", 1),
    A("Dal 2000", "Attentato alla redazione del giornale satirico Charlie Hebdo a Parigi",
      "2015", ["2013", "2016", "2017"],
      "dopo l'attacco milioni di persone sfilirono in Francia con il motto «Je suis Charlie», in difesa della libertà di stampa.", 2, True),
    A("Dal 2000", "Inizia il giro del mondo a energia solare dell'aereo Solar Impulse 2",
      "2015", ["2013", "2014", "2016"],
      "gli aviatori svizzeri Bertrand Piccard e André Borschberg completarono l'impresa nel 2016 senza usare una goccia di carburante.", 3),
    A("Dal 2000", "Donald Trump vince le elezioni presidenziali statunitensi",
      "2016", ["2012", "2014", "2015"],
      "contro i pronostici dei sondaggi sconfisse Hillary Clinton conquistando gli Stati chiave come Pennsylvania e Michigan.", 1),
    A("Dal 2000", "Viene lanciato il videogioco a realtà aumentata Pokémon GO",
      "2016", ["2018", "2020", "2021"],
      "milioni di persone scesero in strada per catturare i Pokémon: in poche settimane l'app fece registrare record di incassi.", 1),
    A("Dal 2000", "Muore Stephen Hawking, celebre cosmologo britannico",
      "2018", ["2016", "2019", "2020"],
      "alla SLA era stata diagnosticata a 21 anni dandogli pochi anni di vita: studiò i buchi neri fino a 76 anni.", 1),
    A("Dal 2000", "Dodici ragazzi e il loro allenatore vengono salvati dalla grotta allagata di Tham Luang, in Thailandia",
      "2018", ["2015", "2017", "2020"],
      "il salvataggio durò 18 giorni: i ragazzi furono estratti uno alla volta da sommozzatori ed esperti internazionali.", 2),
    A("Dal 2000", "Scoppia lo scandalo Cambridge Analytica sull'uso improprio dei dati di Facebook",
      "2018", ["2015", "2016", "2017"],
      "le rivelazioni sulla profilazione politica costarono a Facebook una multa record dalla FTC e l'audizione di Zuckerberg al Congresso.", 2),
    A("Dal 2000", "Il movimento Fridays for Future portato da Greta Thunberg scende in piazza a livello globale",
      "2019", ["2020", "2021", "2023"],
      "nato da uno sciopero solitario davanti al parlamento svedese, il movimento mobilitò milioni di giovani in tutto il mondo.", 2),
    A("Dal 2000", "La SpaceX porta per la prima volta astronauti sulla ISS con una capsula privata (missione Demo-2)",
      "2020", ["2018", "2021", "2022"],
      "fu il primo lancio spaziale con equipaggio dagli Stati Uniti dal ritiro delle navette, avvenuto nel 2011.", 2),
    A("Dal 2000", "Enorme esplosione al porto di Beirut",
      "2020", ["2018", "2019", "2021"],
      "l'esplosione di centinaia di tonnellate di nitrato di ammonio stoccato danneggiò metà della città e fu avvertita a centinaia di chilometri.", 2),
    A("Dal 2000", "Proteste globali Black Lives Matter dopo la morte di George Floyd",
      "2020", ["2016", "2018", "2019"],
      "nate negli Stati Uniti, le manifestazioni si diffusero in decine di Paesi, rilanciando il dibattito su polizia e discriminazioni.", 2, True),
    A("Dal 2000", "Il Regno Unito autorizza il primo vaccino anti-Covid (Pfizer/BioNTech)",
      "2020", ["2021", "2022", "2023"],
      "fu il primo Paese occidentale ad approvarlo: pochi giorni dopo iniziò la più rapida campagna di vaccinazione di massa della storia.", 2),
    A("Dal 2000", "La nave portacontainer Ever Given si incaglia e blocca il Canale di Suez",
      "2021", ["2019", "2022", "2023"],
      "per sei giorni una delle arterie commerciali più importanti del mondo restò inagibile, con centinaia di navi in coda.", 1),
    A("Dal 2000", "Assalto al Capitol degli Stati Uniti durante la certificazione delle elezioni presidenziali",
      "2021", ["2017", "2020", "2022"],
      "il Congresso confermò comunque la vittoria di Joe Biden quella stessa notte: l'episodio portò al secondo impeachment di Trump.", 2, True),
    A("Dal 2000", "I talebani rientrano a Kabul e riprendono il controllo dell'Afghanistan",
      "2021", ["2015", "2019", "2020"],
      "la presa della capitale avvenne mentre gli Stati Uniti completavano il ritiro dopo quasi vent'anni di presenza militare.", 2, True),
    A("Dal 2000", "Jeff Bezos vola nello spazio con la navicella New Shepard di Blue Origin",
      "2021", ["2022", "2023", "2024"],
      "il volo suborbitale durò poco più di dieci minuti: nove giorni prima era salito nello spazio il rivale Richard Branson.", 2),
    A("Dal 2000", "Muore Pelé, leggenda del calcio brasiliano",
      "2022", ["2020", "2023", "2024"],
      "unico calciatore ad aver vinto tre Mondiali (1958, 1962 e 1970), fu per decenni ambasciatore globale dello sport.", 1),
    A("Dal 2000", "Viene lanciato pubblicamente ChatGPT",
      "2022", ["2020", "2021", "2023"],
      "in due mesi superò i 100 milioni di utenti, diventando l'applicazione consumer più veloce della storia fino ad allora.", 1),
    A("Dal 2000", "Violentissimo terremoto colpisce la Turchia e la Siria",
      "2023", ["2020", "2021", "2022"],
      "il sisma di magnitudo 7,8 causò oltre 50 000 vittime: la zona si trova all'incrocio tra le placche anatolica, arabica e africana.", 2),
    A("Dal 2000", "La sonda indiana Chandrayaan-3 alluna vicino al polo sud della Luna",
      "2023", ["2024", "2025", "2026"],
      "l'India divenne il quarto Paese a far atterrare una sonda sulla Luna e il primo al polo sud lunare.", 2),
    A("Dal 2000", "Un'eclissi solare totale attraversa il Nord America",
      "2024", ["2021", "2025", "2026"],
      "la fascia di totalità, dal Texas al Maine, attraversò Messico, Stati Uniti e Canada: milioni di persone si spostarono per vederla.", 2),
    A("Dal 2000", "Il guasto di CrowdStrike blocca milioni di computer Windows in tutto il mondo",
      "2024", ["2022", "2023", "2025"],
      "un aggiornamento difettoso del software di cybersecurity paralizzò aeroporti, banche e ospedali: l'incidente informatico più costoso mai verificatosi.", 2),
    A("Dal 2000", "Il premio Nobel per la fisica viene assegnato ai pionieri dell'apprendimento automatico",
      "2024", ["2021", "2022", "2023"],
      "John Hopfield e Geoffrey Hinton ricevettero il premio per le reti neurali: Hinton definì il riconoscimento «incredulo».", 3),
    A("Dal 2000", "Muore papa Francesco: il conclave elegge Leone XIV, primo papa nato negli Stati Uniti",
      "2025", ["2026", "2027", "2029"],
      "Robert Prevost, arcivescovo nato a Chicago, scelse il nome in riferimento a Leone XIII, pontefice della dottrina sociale della Chiesa.", 1),
    A("Dal 2000", "Ha inizio il Giubileo ordinario della Chiesa cattolica a Roma",
      "2025", ["2022", "2026", "2028"],
      "la Porta Santa di San Pietro fu aperta la sera di Natale 2024, ma l'Anno Santo si svolge per tutto il 2025: primo Giubileo ordinario dal Grande Giubileo del 2000.", 1),
]

assert len(NEW_CARDS) == 78, f"attese 78 nuove carte, trovate {len(NEW_CARDS)}"


def main():
    # 1) carica le carte originali con indicazione del file d'origine
    origins = []  # lista di (origine, carta)
    for fname in ORIG_FILES:
        with open(os.path.join(DIR, fname), encoding="utf-8") as fh:
            data = json.load(fh)
        for c in data["carte"]:
            origins.append((fname, c))
    print(f"Carte originali: {len(origins)}")

    # 2) rimuove l'eccesso nelle categorie sovrabbondanti,
    #    ripartendo la riduzione equamente tra i tre file (prima i numeri piu alti)
    by_cat_origin = {}
    for origin, c in origins:
        by_cat_origin.setdefault((c["epoca"], origin), []).append(c)

    removed = 0
    for cat in CATEGORIES:
        total = sum(len(v) for (k, _), v in by_cat_origin.items() if k == cat)
        excess = total - PER_CATEGORY
        if excess <= 0:
            continue
        origins_of_cat = [origin for (c_, origin) in by_cat_origin if c_ == cat]
        counts = {o: len(by_cat_origin[(cat, o)]) for o in origins_of_cat}
        # base pari per ogni file, il resto ai file piu popolosi
        drops = {o: excess // len(origins_of_cat) for o in origins_of_cat}
        for o in sorted(origins_of_cat, key=lambda o: -counts[o])[: excess % len(origins_of_cat)]:
            drops[o] += 1
        for o, n in drops.items():
            pool = sorted(by_cat_origin[(cat, o)], key=lambda c: -c["numero"])
            by_cat_origin[(cat, o)] = pool[n:]
            removed += n
    print(f"Carte rimosse per eccesso: {removed}")

    kept = []
    for (cat, origin), cards in by_cat_origin.items():
        for c in cards:
            kept.append((origin, c))
    print(f"Carte conservate: {len(kept)}")

    # 3) aggiunge le nuove carte
    merged = kept
    next_num = max(c["numero"] for _, c in merged) + 1
    for i, (epoca, titolo, anno, distrattori, curiosita, livello, delicato) in enumerate(NEW_CARDS):
        card = build_card(next_num + i, epoca, titolo, anno, distrattori, curiosita, livello, delicato)
        merged.append(("nuove", card))
    print(f"Carte totali dopo integrazione: {len(merged)}")

    # 4) verifica: 150 per categoria
    counts = {}
    for _, c in merged:
        counts[c["epoca"]] = counts.get(c["epoca"], 0) + 1
    for cat in CATEGORIES:
        ok = "OK" if counts.get(cat) == PER_CATEGORY else f"ERRORE ({counts.get(cat)})"
        print(f"  {cat}: {counts.get(cat)} {ok}")
    if any(counts.get(cat) != PER_CATEGORY for cat in CATEGORIES):
        sys.exit("bilanciamento non raggiunto, interrotto")

    # 5) ridistribuisce in 3 file da 300: blocchi da 50 carte per categoria,
    #    numerazione progressiva 1-900
    per_file = {0: [], 1: [], 2: []}
    for cat in CATEGORIES:
        pool = sorted([c for _, c in merged if c["epoca"] == cat], key=lambda c: c["numero"])
        for i in range(3):
            per_file[i].extend(pool[i * 50:(i + 1) * 50])

    for i, (fname, start) in enumerate(OUT_FILES):
        cards = per_file[i]
        for j, c in enumerate(cards):
            c["numero"] = start + 1 + j
        out = {"numero_iniziale": start + 1, "carte": cards}
        path = os.path.join(DIR, fname)
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            json.dump(out, fh, ensure_ascii=False, indent=2)
            fh.write("\n")
        fc = {}
        for c in cards:
            fc[c["epoca"]] = fc.get(c["epoca"], 0) + 1
        print(f"Scritto {fname}: {len(cards)} carte -> " + ", ".join(f"{cat} {fc[cat]}" for cat in CATEGORIES))

    print("Bilanciamento completato.")


if __name__ == "__main__":
    main()
