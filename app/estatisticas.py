import pandas as pd

COLUNAS_OBRIGATORIAS = ["ponto", "x", "y", "elevacao"]
    

def carregar_pontos(caminho):
    """Lê o CSV e confere se as colunas necessárias existem."""
    tabela = pd.read_csv(caminho)
    faltando = [c for c in COLUNAS_OBRIGATORIAS if c not in tabela.columns]
    if faltando:
        raise ValueError(f"Colunas ausentes no arquivo: {faltando}")
    return tabela


def calcular_estatisticas(tabela):
    """Calcula as estatísticas de elevação dos pontos."""
    elevacao = tabela["elevacao"]
    return {
        "quantidade_pontos": int(len(tabela)),
        "elevacao_minima": round(float(elevacao.min()), 2),
        "elevacao_maxima": round(float(elevacao.max()), 2),
        "elevacao_media": round(float(elevacao.mean()), 2),
        "amplitude": round(float(elevacao.max() - elevacao.min()), 2),
    }


if __name__ == "__main__":
    pontos = carregar_pontos("data/exemplos/pontos_exemplo.csv")
    for nome, valor in calcular_estatisticas(pontos).items():
        print(f"{nome}: {valor}")