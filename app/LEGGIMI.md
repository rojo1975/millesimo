# Millesimo · gestione carte

App web locale per consultare, modificare e controllare i file JSON delle carte (decisione D19).

## Avvio

Dalla cartella principale del repository:

```bash
pip install -r app/requirements.txt
python app/app.py
```

Apri <http://127.0.0.1:5050>. Per cambiare porta: `PORTA=5060 python app/app.py` (su Windows `set PORTA=5060` prima del comando).

L'app ascolta solo su `127.0.0.1`: non è raggiungibile da altri computer.

## Cosa fa

- **Elenco** delle carte del file scelto, con ricerca (titolo, anno, numero) e filtri per epoca, stato della fonte, livello e problemi. Il pallino a destra è lo stato della fonte: verde verificata, ocra proposta, grigio senza fonte, rosso errore.
- **Scheda** della carta: numero, epoca, livello, fatto, titolo breve, opzioni con la risposta giusta, curiosità, tema delicato, una o più fonti con link. `Ctrl+S` salva.
- **Controlli** mentre scrivi, gli stessi del generatore:
  - errori che bloccano il salvataggio: campi mancanti, fonte «verificata» non autorevole o senza data, opzioni con lo stesso anno, titolo o numero ripetuto;
  - avvisi: senza fonte o solo proposta, stesso anno di un'altra carta, opzioni non in ordine, date nel futuro, titolo lungo sul retro senza `breve`, curiosità mancante.
- **Barra in alto**: totale carte, fonti, percentuali A–D (in rosso se una lettera si scosta più di 5 punti dal 25%), carte con errori e avvisi.
- **Bilancia lettere**: porta A–D al 25% con `bilancia_lettere.py` e salva il file.
- **Anteprima PDF** della carta in modalità Finestra o A–D, con il generatore.
- **Commit**: mostra i file modificati, scegli quali includere, scrivi il messaggio; il push su GitHub è facoltativo.

## Note

- I file JSON restano la fonte dei dati e vengono riscritti con indentazione 2 e caratteri accentati in chiaro.
- Se un file cambia fuori dall'app (per esempio in VS Code) dopo che l'hai aperto, il salvataggio viene rifiutato: premi «Ricarica».
- Una carta nuova parte con la lettera giusta meno usata nel file, per non sbilanciare il mazzo.
- Elencati i JSON di carte nella cartella `generatore/`; sono esclusi `fonti_autorevoli.json` e le cache di verifica.
