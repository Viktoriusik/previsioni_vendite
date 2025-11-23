# Parte 3 - Analisi esplorativa
'''
6. Calcolare vendite totali per prodotto.
7. Individuare il prodotto più venduto e quello meno venduto.
8. Calcolare vendite medie giornaliere.
'''
from parte2 import dataset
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