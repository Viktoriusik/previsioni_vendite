# Parte 2 - Pulizia
'''
3. Gestire valori mancanti (es. sostituire con 0 o media).
4. Rimuovere duplicati.
5. Verificare che i tipi di dato siano corretti (date come datetime, quantità come numeri, ecc.).
'''
from parte1 import dataset
import pandas as pd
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