import matplotlib.pyplot as plt
import pandas as pd


def plot_faturamento_categoria(faturamento_categoria: pd.Series):
    plt.figure(figsize=(8, 5))
    faturamento_categoria.plot(kind='bar')
    plt.title('Faturamento por Categoria')
    plt.xlabel('Categoria')
    plt.ylabel('Faturamento (R$)')
    plt.tight_layout()
    plt.show()


def plot_faturamento_diario(faturamento_dia: pd.Series):
    plt.figure(figsize=(10, 5))
    faturamento_dia.plot(marker='o')
    plt.title('Evolução Diária do Faturamento')
    plt.xlabel('Data')
    plt.ylabel('Faturamento (R$)')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()


def plot_faturamento_mensal(faturamento_mes: pd.Series):
    plt.figure(figsize=(8, 5))
    faturamento_mes.plot(marker='o')
    plt.title('Evolução Mensal do Faturamento')
    plt.xlabel('Mês')
    plt.ylabel('Faturamento (R$)')
    plt.tight_layout()
    plt.show()
