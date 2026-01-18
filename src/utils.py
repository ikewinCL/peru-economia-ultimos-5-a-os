
"""
Utilidades comunes para el proyecto.
- Formateo de números
- Estilos de gráficos
"""
from __future__ import annotations
import locale
from contextlib import contextmanager

# Asegurar separadores en español (puedes ajustar según tu SO)
@contextmanager
def spanish_locale():
    try:
        locale.setlocale(locale.LC_ALL, 'es_ES.UTF-8')
    except Exception:
        # Fallback si no está instalado
        locale.setlocale(locale.LC_ALL, '')
    yield


def miles(x: float) -> str:
    """Formatea un número con separador de miles.
    """
    with spanish_locale():
        try:
            return locale.format_string('%0.0f', x, grouping=True)
        except Exception:
            return f"{x:,.0f}"

# Estilos por defecto de matplotlib/seaborn en español
import matplotlib.pyplot as plt
import seaborn as sns

def configurar_estilo():
    sns.set_theme(style='whitegrid', context='talk', palette='Set2')
    plt.rcParams['axes.titlesize'] = 16
    plt.rcParams['axes.labelsize'] = 13
    plt.rcParams['font.size'] = 12
    plt.rcParams['figure.dpi'] = 130
    plt.rcParams['figure.figsize'] = (9, 5)
