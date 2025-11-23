# Progetto #1 - Previsioni vendite

## Descrizione del progetto

Questo progetto lavora su un dataset di vendite storiche per comprendere i dati, pulirli, trasformarli e produrre previsioni di base usando **Python puro** e **Pandas**.

Obiettivo principale:

- Esplorazione del dataset
- Pulizia e gestione dei valori mancanti o duplicati
- Analisi esplorativa e calcolo di statistiche sulle vendite
- Creazione di previsioni semplici

---

## Dataset (esempio di struttura)

Data - data della vendita
Prodotto - nome o codice prodotto
Vendite - quantità venduta quel giorno
Prezzo - prezzo unitario (opzionale)

## Note

- I dati possono contenere **valori mancanti**, **duplicati** o **inconsistenze**.
- Il campo `Prezzo` è opzionale.

---

## Consegna

### Parte 1 - Caricamento e esplorazione dati

1. Leggere il dataset con Pandas.
2. Visualizzare le prime righe, la struttura (.info()), e statistiche descrittive (.describe()).

### Parte 2 - Pulizia

3. Gestire valori mancanti (es. sostituire con 0 o media).
4. Rimuovere duplicati.
5. Verificare che i tipi di dato siano corretti (date come datetime, quantità come numeri, ecc.).

### Parte 3 - Analisi esplorativa

6. Calcolare vendite totali per prodotto.
7. Individuare il prodotto più venduto e quello meno venduto.
8. Calcolare vendite medie giornaliere.

---

## Struttura dei file

**dataset.csv** - Il file contenente i dati storici delle vendite
**parte1.py** - Caricamento e esplorazione dati (Parte 1)
**parte2.py** - Pulizia dati (Parte 2)
**parte3.py** - Analisi esplorativa (Parte 3)
**main.py** - Codice completo che integra tutte le parti per produrre le previsioni finali

---

## Requisiti

- Python 3.x
- Pandas
- NumPy

**Installazione librerie:**

```bash
pip install pandas numpy