import pandas as pd
import plotly.express as px
import numpy as np
import plotly.io as pio
import webbrowser
import os
import time

# Força o renderizador para o navegador padrão
pio.renderers.default = "browser"

# 1. GERAÇÃO DE DADOS
np.random.seed(42)
data = {
    'produto': [f'Lux Item {i}' for i in range(1, 51)],
    'preco': np.random.uniform(100, 5000, 50),
    'vendas': np.random.randint(1, 1000, 50),
    'popularidade': np.random.uniform(10, 100, 50),
    'categoria': np.random.choice(['Tech', 'Fashion', 'Fragrance', 'Jewelry'], 50)
}
df = pd.DataFrame(data)

# 2. FUNÇÃO DE ESTILO RADICAL (NEON DARK)
def aplicar_estilo(fig, titulo):
    fig.update_layout(
        title=dict(text=titulo.upper(), font=dict(size=26, color='#ff00e6')),
        paper_bgcolor='#050505',
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(color="#00f2ff"),
        template="plotly_dark"
    )
    return fig

# 3. CRIAÇÃO DOS GRÁFICOS
figs = []

# Gráfico 1: Scatter (Customizado)
fig1 = px.scatter(df, x="preco", y="vendas", color="categoria", size="popularidade")
figs.append(aplicar_estilo(fig1, "Análise Radical: Preço vs Vendas"))

# Gráfico 2: Histograma
fig2 = px.histogram(df, x="preco", nbins=15, color_discrete_sequence=['#ff00e6'])
figs.append(aplicar_estilo(fig2, "Distribuição de Preços"))

# Gráfico 3: Boxplot
fig3 = px.box(df, x="categoria", y="vendas", color="categoria")
figs.append(aplicar_estilo(fig3, "Variabilidade por Categoria"))

# Gráfico 4: Sunburst
fig4 = px.sunburst(df, path=['categoria', 'produto'], values='vendas', color_continuous_scale='RdPu')
figs.append(aplicar_estilo(fig4, "Mapa Hierárquico"))

# Gráfico 5: Versão Padrão (Requisito do PDF)
figs.append(px.scatter(df, x="preco", y="vendas", title="VERSÃO PADRÃO SEM ESTILO"))

# 4. EXPORTAÇÃO E ABERTURA AUTOMÁTICA NO NAVEGADOR
for i, fig in enumerate(figs):
    path = os.path.abspath(f"Gráfico{i}.html")
    fig.write_html(path)
    webbrowser.open(f"file://{path}")
    time.sleep(1) # Delay para evitar bloqueio de pop-up do navegador

print("Processo concluído. Verifique as abas no seu navegador.")