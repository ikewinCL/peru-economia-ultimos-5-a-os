
import os
import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title='Perú: Economía — Últimos 5 años', page_icon='📊', layout='wide')

st.title('📊 Perú: Economía y Crecimiento — Últimos 5 Años')

st.markdown(
    """
    Este tablero carga indicadores **anuales** del **Banco Mundial (WDI)** y muestra la
    evolución reciente del Perú. Si no hay datos procesados, intenta generarlos al vuelo.
    """
)

PROC = 'data/processed/indicadores_peru.csv'

if not os.path.exists(PROC):
    st.info('No se encontró el dataset procesado. Intentando descargar desde la API del Banco Mundial…')
    import subprocess, sys
    try:
        subprocess.check_call([sys.executable, '-m', 'src.data_fetch', '--pais', 'PER', '--anios', '5'])
    except Exception as e:
        st.error('No fue posible descargar datos automáticamente. Verifica tu conexión a internet y vuelve a cargar.')

if os.path.exists(PROC):
    df = pd.read_csv(PROC)
else:
    st.stop()

# Controles
st.sidebar.header('⚙️ Controles')
indicadores = {
    'Crecimiento del PBI (% anual)': 'gdp_growth_pct',
    'PBI (US$ corrientes)': 'gdp_current_usd',
    'Inflación, IPC (% anual)': 'inflation_cpi_pct',
    'Desempleo (% fuerza laboral)': 'unemployment_pct',
    'Tipo de cambio (PEN por US$)': 'fx_lcu_per_usd',
    'Cuenta corriente (% del PBI)': 'current_account_gdp_pct',
}

seleccionados = st.sidebar.multiselect('Indicadores a graficar', list(indicadores.keys()), default=['Crecimiento del PBI (% anual)', 'Inflación, IPC (% anual)'])

# Gráfico principal
long = df.melt(id_vars='year', value_vars=[indicadores[k] for k in indicadores], var_name='indicador', value_name='valor')
map_name = {v:k for k,v in indicadores.items()}
long['indicador'] = long['indicador'].map(map_name)

mask = long['indicador'].isin(seleccionados)
fig = px.line(long[mask], x='year', y='valor', color='indicador', markers=True,
              labels={'year':'Año', 'valor':'Valor', 'indicador':'Indicador'},
              template='plotly_white')
fig.update_layout(legend_title_text='Indicador', hovermode='x unified')

st.plotly_chart(fig, use_container_width=True)

# Tarjetas KPI
col1, col2, col3 = st.columns(3)
ultimo = int(df['year'].max())
primero = int(df['year'].min())

def var_titulo(col, etiqueta, colname):
    try:
        v_last = df.loc[df['year']==ultimo, colname].values[0]
        v_first = df.loc[df['year']==primero, colname].values[0]
        delta = None if pd.isna(v_last) or pd.isna(v_first) else v_last - v_first
    except Exception:
        v_last, delta = None, None
    col.metric(etiqueta, f"{v_last:,.2f}" if pd.notna(v_last) else '—', delta=f"{delta:,.2f}" if delta is not None else None)

with col1:
    var_titulo(col1, 'Crec. PBI (% a/a)', 'gdp_growth_pct')
with col2:
    var_titulo(col2, 'Inflación (% a/a)', 'inflation_cpi_pct')
with col3:
    var_titulo(col3, 'Desempleo (%)', 'unemployment_pct')

st.caption('Fuente: World Development Indicators (Banco Mundial). Algunas series pueden estar sujetas a revisiones.')
