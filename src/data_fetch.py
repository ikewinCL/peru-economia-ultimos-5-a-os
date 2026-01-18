
"""
Descarga y prepara indicadores macroeconómicos del Perú desde el World Bank (WDI),
recorta a los últimos N años disponibles y guarda CSVs en data/.

Uso:
    python -m src.data_fetch --pais PER --anios 5

Indicadores incluidos (códigos WDI):
- Crecimiento del PBI (% anual): NY.GDP.MKTP.KD.ZG
- PBI (US$ corrientes): NY.GDP.MKTP.CD
- Inflación (% anual): FP.CPI.TOTL.ZG
- Desempleo (%): SL.UEM.TOTL.ZS
- Tipo de cambio oficial (LCU/US$): PA.NUS.FCRF
- Cuenta corriente (% PBI): BN.CAB.XOKA.GD.ZS

Notas:
- No requiere API key. Respuestas JSON paginadas de api.worldbank.org.
"""
from __future__ import annotations
import argparse
import os
import sys
import json
import time
import math
from typing import Dict, List
import pandas as pd
import requests

BASE_URL = "https://api.worldbank.org/v2/country/{country}/indicator/{indicator}?format=json&per_page=20000"

INDICADORES = {
    'gdp_growth_pct': 'NY.GDP.MKTP.KD.ZG',
    'gdp_current_usd': 'NY.GDP.MKTP.CD',
    'inflation_cpi_pct': 'FP.CPI.TOTL.ZG',
    'unemployment_pct': 'SL.UEM.TOTL.ZS',
    'fx_lcu_per_usd': 'PA.NUS.FCRF',
    'current_account_gdp_pct': 'BN.CAB.XOKA.GD.ZS',
}


def fetch_indicator(country: str, indicator: str) -> pd.DataFrame:
    """Descarga una serie para un país e indicador WDI y devuelve DataFrame ordenado por año asc.
    Estructura: country, indicator, year, value
    """
    url = BASE_URL.format(country=country, indicator=indicator)
    resp = requests.get(url, timeout=30)
    resp.raise_for_status()
    data = resp.json()

    # data[1] contiene la lista de observaciones
    if not isinstance(data, list) or len(data) < 2 or data[1] is None:
        return pd.DataFrame(columns=['country', 'indicator', 'year', 'value'])

    obs = data[1]
    records = []
    for row in obs:
        y = row.get('date')
        v = row.get('value')
        try:
            y = int(y)
        except Exception:
            continue
        records.append({
            'country': country,
            'indicator': indicator,
            'year': y,
            'value': float(v) if v is not None else None,
        })
    df = pd.DataFrame(records).sort_values('year')
    return df


def build_wide_table(country: str, last_n_years: int) -> pd.DataFrame:
    """Descarga todas las series, genera una tabla wide por año, recorta a los últimos N años con datos para >=1 serie.
    """
    series = {}
    for key, code in INDICADORES.items():
        df = fetch_indicator(country, code)
        df = df.dropna(subset=['value'])
        df = df[['year', 'value']].rename(columns={'value': key})
        series[key] = df
        time.sleep(0.5)  # cortesía a la API

    # Unir por año (outer join para no perder años de otras series)
    from functools import reduce
    dfs = list(series.values())
    wide = reduce(lambda left, right: pd.merge(left, right, on='year', how='outer'), dfs)
    wide = wide.sort_values('year')

    # Recortar últimos N años con algún dato
    years_with_any = wide.dropna(how='all', subset=list(INDICADORES.keys()))['year']
    if years_with_any.empty:
        return wide
    last_year = years_with_any.max()
    cutoff = last_year - (last_n_years - 1)
    wide5 = wide[wide['year'].between(cutoff, last_year)].reset_index(drop=True)
    return wide5


def main():
    parser = argparse.ArgumentParser(description='Descargar indicadores WDI para Perú (u otro país) y preparar dataset de los últimos N años.')
    parser.add_argument('--pais', default='PER', help='Código ISO alpha-3 del país (ej. PER)')
    parser.add_argument('--anios', type=int, default=5, help='Últimos N años a conservar')
    args = parser.parse_args()

    os.makedirs('data/raw', exist_ok=True)
    os.makedirs('data/processed', exist_ok=True)

    # Descargar y construir tabla
    wide = build_wide_table(args.pais, args.anios)

    # Guardar
    raw_path = os.path.join('data', 'raw', f'raw_wdi_{args.pais}.csv')
    proc_path = os.path.join('data', 'processed', f'indicadores_{args.pais.lower()}.csv')
    wide.to_csv(proc_path, index=False)

    # También exportar a Excel
    try:
        wide.to_excel(os.path.join('data', 'processed', f'indicadores_{args.pais.lower()}.xlsx'), index=False)
    except Exception:
        pass

    print(f"Guardado: {proc_path}")

if __name__ == '__main__':
    main()
