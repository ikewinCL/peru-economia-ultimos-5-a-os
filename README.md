
# 📊 Perú: Economía y Crecimiento — Últimos 5 Años

Proyecto de **análisis de datos** y **visualización interactiva** sobre la economía del Perú en los últimos cinco años. Incluye indicadores como **crecimiento del PBI**, **PBI nominal**, **inflación**, **desempleo**, **tipo de cambio** y más. Además, se incorpora información de la **moneda** (sol peruano, PEN).

> **Datos abiertos** y reproducibles: los datos se descargan automáticamente desde el **World Bank (WDI)** y se complementan con **INEI** y el **BCRP** cuando es necesario.

## 🧭 Objetivos
- Medir y visualizar la evolución de indicadores macroeconómicos clave del Perú en los últimos 5 años.
- Entender relaciones entre crecimiento, inflación, tipo de cambio y otros.
- Proveer una app **Streamlit** lista para desplegar localmente o en la nube.

## 🗂️ Estructura del repositorio
```
peru-economia-ultimos-5-anos/
├── app/
│   └── Peru_dashboard.py         # App Streamlit (visual, interactiva)
├── data/
│   ├── raw/                      # Datos crudos descargados (CSV)
│   └── processed/                # Datos procesados/limpios (CSV)
├── notebooks/
│   └── 01_exploracion.ipynb      # Notebook de exploración y gráficos
├── src/
│   ├── data_fetch.py             # Descarga de indicadores (WDI, INEI/BCRP)
│   └── utils.py                  # Funciones auxiliares y estilos
├── charts/                       # Imágenes exportadas de gráficos
├── assets/                       # Recursos estáticos (logos, etc.)
├── requirements.txt
├── LICENSE
└── README.md
```

## 🔎 Indicadores (códigos WDI usados)
- **Crecimiento del PBI (% anual)**: `NY.GDP.MKTP.KD.ZG`
- **PBI (US$ corrientes)**: `NY.GDP.MKTP.CD`
- **Inflación, precios al consumidor (% anual)**: `FP.CPI.TOTL.ZG`
- **Desempleo total (% de la fuerza laboral)**: `SL.UEM.TOTL.ZS`
- **Tipo de cambio oficial (moneda local por US$)**: `PA.NUS.FCRF`
- **Cuenta corriente (% del PBI)**: `BN.CAB.XOKA.GD.ZS`

> Fuente principal: **World Development Indicators (WDI)**.

## 💰 Moneda
- **Nombre**: Sol peruano
- **Código ISO 4217**: PEN
- **Símbolo**: `S/`
- **Emisor**: Banco Central de Reserva del Perú (BCRP)

## 🚀 Cómo ejecutar
1. Clona el repo y crea un entorno:
   ```bash
   git clone <tu-fork-o-repo>.git
   cd peru-economia-ultimos-5-anos
   python -m venv .venv
   source .venv/bin/activate  # Windows: .venv\Scripts\activate
   pip install -r requirements.txt
   ```
2. Descarga y prepara datos (descarga desde la API del Banco Mundial):
   ```bash
   python -m src.data_fetch --pais PER --anios 5
   ```
3. Abre la app interactiva (se abrirá en tu navegador):
   ```bash
   streamlit run app/Peru_dashboard.py
   ```

## 🧩 Librerías usadas y para qué
- **pandas/numpy**: manipulación de datos.
- **requests**: consumo de APIs (World Bank, etc.).
- **matplotlib/seaborn**: gráficos estáticos bonitos.
- **plotly**: gráficos interactivos.
- **streamlit**: app web para explorar indicadores.

## 📈 ¿Qué verás?
- Tendencias de **crecimiento del PBI** e **inflación** (últimos 5 años).
- Evolución del **tipo de cambio** PEN/USD (WDI, anual) y vínculos con inflación.
- PBI nominal y cuenta corriente.
- Tableros interactivos con comparaciones y anotaciones.

## 🔗 Fuentes de datos (principales)
- **World Bank / WDI** (API): indicadores macroeconómicos.
- **INEI**: series de **IPC** (Lima y nacional) y reportes mensuales.
- **BCRP**: series de **tipo de cambio** y reportes de inflación.

## 📝 Notas metodológicas
- El script **detecta automáticamente los últimos años con datos disponibles** y recorta a los últimos 5.
- Para evitar quiebres de serie, se privilegia **WDI** (consistencia internacional). Para mayor granularidad (mensual), consulta **INEI/BCRP**.
- Todos los gráficos están **rotulados en español** y usan formato de miles adecuado.

## 🧪 Pruebas rápidas
- Ejecuta `python -m src.data_fetch --pais PER --anios 5` y revisa `data/processed/indicadores_peru.csv`.
- Luego, `streamlit run app/Peru_dashboard.py`.

## 📌 Licencia
MIT — úsalo, mejóralo y compártelo citando la fuente.
