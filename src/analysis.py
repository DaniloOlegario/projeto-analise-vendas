import pandas as pd


def calcular_metricas_gerais(df: pd.DataFrame) -> dict:
    """
    Calcula métricas gerais de faturamento.

    Retorna:
    - faturamento_total
    - media_vendas
    """

    faturamento_total = df['faturamento'].sum()
    media_vendas = df['faturamento'].mean()

    return {
        'faturamento_total': faturamento_total,
        'media_vendas': media_vendas
    }


def faturamento_por_categoria(df: pd.DataFrame) -> pd.Series:
    """
    Calcula o faturamento total por categoria.
    """

    return (
        df.groupby('categoria')['faturamento']
        .sum()
        .sort_values(ascending=False)
    )


def faturamento_por_produto(df):
    return (
        df.groupby('categoria')['faturamento']
          .sum()
          .sort_values(ascending=False)
    )


def faturamento_temporal(df: pd.DataFrame) -> pd.Series:
    """
    Calcula o faturamento diário.
    """

    return (
        df.groupby('data')['faturamento']
        .sum()
        .sort_index()
    )


def faturamento_mensal(df: pd.DataFrame) -> pd.Series:
    """
    Calcula o faturamento mensal.
    """

    return (
        df.groupby('mes')['faturamento']
        .sum()
        .sort_index()
    )


def ticket_medio_por_categoria(df: pd.DataFrame) -> pd.Series:
    """
    Calcula o ticket médio por categoria.
    """

    return (
        df.groupby('categoria')['faturamento'].sum() /
        df.groupby('categoria')['quantidade'].sum()
    )


def analise_pareto_produtos(df: pd.DataFrame) -> list:
    """
    Retorna os produtos responsáveis por aproximadamente 80% do faturamento.
    """

    faturamento_produto = (
        df.groupby('produto')['faturamento']
        .sum()
        .sort_values(ascending=False)
    )

    percentual_acumulado = faturamento_produto.cumsum() / faturamento_produto.sum()

    produtos_80 = percentual_acumulado[percentual_acumulado <= 0.8].index.tolist()

    return produtos_80
