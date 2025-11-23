# Progetto #1 - Previsioni vendite

import pandas as pd

# Parte 1 - Caricamento e esplorazione dati

# Caricamento del dataset dal file CSV
dataset = pd.read_csv('dataset.csv')
# Intestazione della sezione di esplorazione
print(f'''\n{'='*32}
CARICAMENTO ED ESPLORAZIONE DATI
{'='*32}
\n--- Dataset completo ---\n\n{dataset}
\n--- Prime 5 righe ---\n\n{dataset.head()}''')
# Visualizzazione della struttura del dataset
# .info() mostra: numero di righe, colonne, tipi di dati, valori non nulli
print('\n--- Struttura ---\n')
dataset.info()
# Statistiche descrittive delle colonne numeriche
# # .describe() calcola: count, mean, std, min, 25%, 50%, 75%, max
print(f'\n--- Statistiche descrittive ---\n\n{dataset.describe()}\n')

# Parte 2 - Pulizia

# Gestione valori mancanti
prod_sost = dataset['Prezzo'].apply(lambda v: f"PROD{int(v*100)}" if pd.notna(v) else 'SCONOSCIUTO')
dataset['Prodotto'] = dataset['Prodotto'].fillna(prod_sost)
dataset['Vendite'] = dataset.groupby('Prodotto')['Vendite'].transform(lambda x: x.fillna(x.mean()))
dataset['Prezzo'] = dataset.groupby('Prodotto')['Prezzo'].transform(lambda x: x.fillna(x.max()))
# Rimozione duplicati
dataset.drop_duplicates(inplace=True)
# Conversione tipi di dato
dataset['Data'] = pd.to_datetime(dataset['Data'], errors='coerce')
dataset['Prodotto'] = dataset['Prodotto'].astype('category')
dataset['Vendite'] = pd.to_numeric(dataset['Vendite'].round(0), downcast='unsigned')
dataset['Prezzo'] = dataset['Prezzo'].astype('float64').round(2)
# Visualizzazione risultati
print(f'''{'='*7}
PULIZIA
{'='*7}
\n--- Dataset pulito ---\n\n{dataset}
\n--- Tipi di dati ---
\nData: {dataset['Data'].dtype}
Prodotto: {dataset['Prodotto'].dtype}
Vendite: {dataset['Vendite'].dtype}
Prezzo: {dataset['Prezzo'].dtype}''')

# Parte 3 - Analisi esplorativa

# Calcolo vendite totali per prodotto
vend_tot_prod = dataset.groupby('Prodotto', observed=True)['Vendite'].sum()
# Individuazione prodotto più e meno venduto
prod_piu_vend = vend_tot_prod.idxmax()
prod_meno_vend = vend_tot_prod.idxmin()
# Calcolo vendite medie giornaliere
vend_medie_giorn = dataset.groupby('Data')['Vendite'].mean()
# Visualizzazione risultati
print(f'''\n{'='*19}
ANALISI ESPLORATIVA
{'='*19}
\n--- Vendite totali per prodotto ---
\n{vend_tot_prod.apply(lambda x: f'{x:.0f}').to_string()}
\nProdotto più venduto: {prod_piu_vend}
\nProdotto meno venduto: {prod_meno_vend}
\n--- Vendite medie giornaliere ---
\n{vend_medie_giorn.apply(lambda x: f"{x:.0f}").to_string()}\n''')