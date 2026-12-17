# Statistiche carte per categoria

Analisi dei file JSON del mazzo "Millesimo" (carte 1–900). Ogni carta è classificata per la proprietà `epoca`.

## Riepilogo generale

| File | Range carte | Totale carte |
|---|---|---|
| millesimo_carte_1_300.json | 1–300 | 300 |
| millesimo_carte_301_600.json | 301–600 | 300 |
| millesimo_carte_601_900.json | 601–900 | 300 |
| **Totale complessivo** | 1–900 | **900** |

## millesimo_carte_1_300.json (carte 1–300)

| Categoria | Carte | Percentuale |
|---|---:|---:|
| Antichità | 41 | 13,7 % |
| Medioevo | 46 | 15,3 % |
| Età moderna | 57 | 19,0 % |
| Ottocento | 50 | 16,7 % |
| Novecento | 82 | 27,3 % |
| Dal 2000 | 24 | 8,0 % |
| **Totale** | **300** | **100 %** |

## millesimo_carte_301_600.json (carte 301–600)

| Categoria | Carte | Percentuale |
|---|---:|---:|
| Antichità | 41 | 13,7 % |
| Medioevo | 46 | 15,3 % |
| Età moderna | 57 | 19,0 % |
| Ottocento | 50 | 16,7 % |
| Novecento | 82 | 27,3 % |
| Dal 2000 | 24 | 8,0 % |
| **Totale** | **300** | **100 %** |

## millesimo_carte_601_900.json (carte 601–900)

| Categoria | Carte | Percentuale |
|---|---:|---:|
| Antichità | 45 | 15,0 % |
| Medioevo | 50 | 16,7 % |
| Età moderna | 50 | 16,7 % |
| Ottocento | 50 | 16,7 % |
| Novecento | 50 | 16,7 % |
| Dal 2000 | 55 | 18,3 % |
| **Totale** | **300** | **100 %** |

## Confronto categorie per file

| Categoria | File 1–300 | File 301–600 | File 601–900 | Totale |
|---|---:|---:|---:|---:|
| Antichità | 41 | 41 | 45 | 127 |
| Medioevo | 46 | 46 | 50 | 142 |
| Età moderna | 57 | 57 | 50 | 164 |
| Ottocento | 50 | 50 | 50 | 150 |
| Novecento | 82 | 82 | 50 | 214 |
| Dal 2000 | 24 | 24 | 55 | 103 |
| **Totale** | **300** | **300** | **300** | **900** |

## Osservazioni

- **Novecento** è la categoria più numerosa in assoluto (214 carte, 23,8 % del totale), ma solo grazie ai primi due file: nel file 601–900 è stata ridotta a 50 carte.
- **Dal 2000** è la categoria meno rappresentata nel complesso (103 carte, 11,4 %), pur avendo il valore più alto proprio nel file 601–900 (55 carte).
- I primi due file (1–300 e 301–600) hanno una distribuzione per categoria **identica** (41/46/57/50/82/24).
- Il file 601–900 ha la distribuzione più uniforme: 50 carte per cinque categorie su sei, con Antichità a 45 e Dal 2000 a 55.
- L'Ottocento ha esattamente 50 carte in ciascun file (150 complessive).

---

# File bilanciati (nuova versione del mazzo)

I 3 file `millesimo_bilanciato_*.json` ridistribuiscono il mazzo in modo perfettamente uniforme: **ogni file contiene 300 carte, esattamente 50 per categoria**.

## Distribuzione per file

| Categoria | Bilanciato 1–300 | Bilanciato 301–600 | Bilanciato 601–900 | Totale |
|---|---:|---:|---:|---:|
| Antichità | 50 | 50 | 50 | 150 |
| Medioevo | 50 | 50 | 50 | 150 |
| Età moderna | 50 | 50 | 50 | 150 |
| Ottocento | 50 | 50 | 50 | 150 |
| Novecento | 50 | 50 | 50 | 150 |
| Dal 2000 | 50 | 50 | 50 | 150 |
| **Totale** | **300** | **300** | **300** | **900** |

Percentuale per categoria: **16,7 % in ogni file** (prima: Dal 2000 variava dall'8,0 % al 18,3 %, il Novecento dal 16,7 % al 27,3 %).

## Come è stato ottenuto il bilanciamento

- **78 carte nuove** redatte nelle categorie in difetto: 23 in Antichità, 8 in Medioevo, 47 in Dal 2000 (argomenti non presenti nel mazzo, stesso schema: titolo, 4 opzioni in ordine cronologico, corretta, curiosità, livello, delicato).
- **78 carte rimosse** dalle categorie in eccesso, ripartendo equamente tra i 3 file originali e prima i numeri più alti: 14 da Età moderna (5/5/4) e 64 da Novecento (22/22/20). I file originali restano invariati su disco, quindi nessuna carta è persa.
- **Ridistribuzione**: le 900 carte (150 per categoria) sono state riassegnate in blocchi da 50 per categoria ai 3 file, con numerazione progressiva 1–900 e ordine delle categorie cronologico (Antichità → … → Dal 2000), come nei file originali.
- Lo script `bilancia_mazzo.py` contiene le nuove carte e la logica: è rieseguibile per rigenerare i file.

## Avvertenza sulla distribuzione delle risposte

Le lettere corrette restano sbilanciate a causa del file originale 601–900 (293 carte su 300 avevano risposta «B»): nel mazzo bilanciato complessivo «B» è corretta nel 46,8 % dei casi (A 17,6 %, C 19,0 %, D 16,7 %). L'ordine cronologico delle opzioni è stato mantenuto come convenzione del mazzo, quindi il fenomeno non è correggibile senza cambiare gli anni distrattori o rompere l'ordine: se l'app mescola le opzioni a runtime il problema non sussiste.

