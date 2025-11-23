# Parte 1 - Caricamento e esplorazione dati
'''
1. Leggere il dataset con Pandas.
2. Visualizzare le prime righe, la struttura (.info()), e statistiche descrittive (.describe()).
'''
import pandas as pd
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