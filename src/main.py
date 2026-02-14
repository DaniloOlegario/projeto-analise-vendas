from pathlib import Path

from data_processing import limpar_dados
from analysis import (
    calcular_metricas_gerais,
    faturamento_por_categoria,
    faturamento_por_produto,
    faturamento_temporal,
    faturamento_mensal,
    ticket_medio_por_categoria,
    analise_pareto_produtos,
)
from visualization import (
    plot_faturamento_categoria,
    plot_faturamento_diario,
    plot_faturamento_mensal,
)

# =========================
# Caminhos do projeto
# =========================
BASE_DIR = Path(__file__).resolve().parent.parent

DATA_RAW = BASE_DIR / 'data' / 'raw' / 'vendas.csv'
DATA_PROCESSED = BASE_DIR / 'data' / 'processed' / 'vendas_tratadas.csv'

OUTPUT_DIR = BASE_DIR / 'outputs'
OUTPUT_DIR.mkdir(exist_ok=True)


def main():
    print('🚀 Iniciando pipeline de análise...\n')

    # 1️⃣ Limpeza dos dados
    df = limpar_dados(DATA_RAW, DATA_PROCESSED)

    # 2️⃣ Métricas gerais
    metricas = calcular_metricas_gerais(df)
    print(f"💰 Faturamento total: R$ {metricas['faturamento_total']:.2f}")
    print(f"📊 Média por venda: R$ {metricas['media_vendas']:.2f}\n")

    # 3️⃣ Análises
    fat_categoria = faturamento_por_categoria(df)
    fat_produto = faturamento_por_produto(df)
    fat_dia = faturamento_temporal(df)
    fat_mes = faturamento_mensal(df)
    ticket_medio = ticket_medio_por_categoria(df)

    # 4️⃣ Exportações
    fat_categoria.to_csv(OUTPUT_DIR / 'faturamento_por_categoria.csv')
    fat_produto.to_csv(OUTPUT_DIR / 'faturamento_por_produto.csv')
    fat_dia.to_csv(OUTPUT_DIR / 'faturamento_por_dia.csv')
    fat_mes.to_csv(OUTPUT_DIR / 'faturamento_por_mes.csv')
    ticket_medio.to_csv(OUTPUT_DIR / 'ticket_medio_por_categoria.csv')

    # 5️⃣ Visualizações
    plot_faturamento_categoria(fat_categoria)
    plot_faturamento_diario(fat_dia)
    plot_faturamento_mensal(fat_mes)

    # 6️⃣ Pareto
    produtos_80 = analise_pareto_produtos(df)
    print(f'\n📌 {len(produtos_80)} produtos geram ~80% do faturamento:')
    for p in produtos_80:
        print(f'- {p}')

    print('\n✅ Análise finalizada com sucesso!')


if __name__ == '__main__':
    main()
