import numpy as np
import pandas as pd
import plotly.express as px


def clean_data(df):
    df = df.copy()
    df['data'] = pd.to_datetime(df['data'], errors='coerce')
    df['valor'] = pd.to_numeric(df['valor'], errors='coerce')
    df['categoria'] = df['categoria'].str.strip().str.capitalize().replace('', pd.NA)
    df = df.dropna(subset=['transacao_id', 'data', 'valor', 'categoria'])
    valid_values = df['valor'].gt(0) & np.isfinite(df['valor'])
    df = df[valid_values].drop_duplicates(subset='transacao_id').copy()
    df['mes'] = df['data'].dt.strftime('%Y-%m')
    return df


def summarize(df):
    return {'transacoes': len(df), 'volume_brl': round(float(df['valor'].sum()), 2),
            'ticket_medio_brl': round(float(df['valor'].mean()), 2)}


def by_category(df):
    return df.groupby('categoria')['valor'].sum().sort_values(ascending=False).round(2)


def by_month(df):
    return df.groupby('mes')['valor'].agg(['sum', 'count']).round(2).rename(columns={'sum':'volume_brl','count':'transacoes'})


def pix_by_month(df):
    pix = df['tipo'].astype('string').str.strip().str.lower().eq('pix').fillna(False)
    return df.assign(pix=pix).groupby('mes')['pix'].mean().mul(100).round(2)


def create_charts(df):
    categories = by_category(df).reset_index()
    monthly = by_month(df).reset_index()
    return (px.bar(categories, x='categoria', y='valor', title='Volume por categoria (R$)'),
            px.line(monthly, x='mes', y='volume_brl', markers=True, title='Volume mensal (R$)'))
