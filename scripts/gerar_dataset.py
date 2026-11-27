from pathlib import Path
import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
n = 10_000
start_date = pd.Timestamp('2025-01-01')
dates = start_date + pd.to_timedelta(rng.integers(0, 365, n), unit='D')
customers = pd.DataFrame({'cliente_id': range(1, 801), 'faixa_etaria': rng.choice(['18-25','26-35','36-50','51+'], 800), 'regiao': rng.choice(['Sudeste','Sul','Nordeste','Norte','Centro-Oeste'], 800)})
categories = ['Alimentação','Compras','Transporte','Lazer','Saúde','Educação']
selected_categories = []
for month in dates.month:
    probabilities = [.32,.19,.20,.13,.09,.07] if month < 11 else [.24,.40,.13,.11,.07,.05]
    selected_categories.append(rng.choice(categories, p=probabilities))
base_values = dict(zip(categories, [75, 170, 45, 110, 150, 220]))
values = np.round([base_values[category] * rng.lognormal(0, .65) for category in selected_categories], 2)
methods = [rng.choice(['Pix','Crédito','Débito'], p=[.25 + .025*(month-1), .45-.015*(month-1), .30-.01*(month-1)]) for month in dates.month]
df = pd.DataFrame({'transacao_id':range(1,n+1),'cliente_id':rng.integers(1,801,n),'data':dates.strftime('%Y-%m-%d'),'valor':values,'categoria':selected_categories,'tipo':methods}).merge(customers, on='cliente_id')
df.loc[0:19,'valor'] = np.nan
df.loc[20:29,'data'] = 'inválida'
df.loc[30:39,'categoria'] = ' compras '
df = pd.concat([df, df.iloc[40:65]], ignore_index=True)
df.sample(frac=1, random_state=42).to_csv(Path(__file__).resolve().parent.parent / 'transacoes.csv',index=False)
