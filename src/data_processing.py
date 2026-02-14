from pathlib import Path
import pandas as pd


def limpar_dados(caminho_entrada: Path, caminho_saida: Path) -> pd.DataFrame:
    """
    Limpa e prepara os dados de vendas para análise.
    """

    # =========================
    # 1️⃣ Leitura dos dados
    # =========================
    df = pd.read_csv(caminho_entrada)

    # =========================
    # 2️⃣ Padronização dos nomes
    # =========================
    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(' ', '_')
    )

    # =========================
    # 3️⃣ Renomear colunas para padrão do projeto
    # =========================
    mapa_colunas = {
        'order_date': 'data',
        'quantity': 'quantidade',
        'unit_price': 'preco_unitario',
        'revenue': 'faturamento',
        'product_category': 'categoria',
        'region': 'regiao',
        'customer_segment': 'segmento'
    }

    df = df.rename(columns=mapa_colunas)

    # =========================
    # 4️⃣ Conversão de tipos
    # =========================
    df['data'] = pd.to_datetime(df['data'], errors='coerce')
    df['quantidade'] = pd.to_numeric(df['quantidade'], errors='coerce')
    df['preco_unitario'] = pd.to_numeric(df['preco_unitario'], errors='coerce')
    df['faturamento'] = pd.to_numeric(df['faturamento'], errors='coerce')

    # =========================
    # 5️⃣ Limpeza
    # =========================
    df = df.dropna(subset=['data', 'quantidade', 'preco_unitario', 'faturamento'])
    df = df[(df['quantidade'] > 0) & (df['preco_unitario'] > 0)]

    # =========================
    # 6️⃣ Features auxiliares
    # =========================
    df['mes'] = df['data'].dt.to_period('M')

    # =========================
    # 7️⃣ Salvar dados tratados
    # =========================
    caminho_saida.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(caminho_saida, index=False)

    return df
