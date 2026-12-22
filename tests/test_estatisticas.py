import pandas as pd
import pytest

from app.estatisticas import calcular_estatisticas, carregar_pontos

def tabela_exemplo():
    return pd.DataFrame({
        "ponto": ["P001", "P002", "P003", "P004"],
        "x": [610000.0, 610010.0, 610020.0, 610030.0],
         "y": [7790000.0, 7790010.0, 7790020.0, 7790030.0],
        "elevacao": [850.50, 851.20, 849.80, 852.10],
    })

def test_estatisticas_do_exemplo():
    resultado = calcular_estatisticas(tabela_exemplo())
    assert resultado["quantidade_pontos"] == 4
    assert resultado["elevacao_minima"] == pytest.approx(849.80)
    assert resultado["elevacao_maxima"] == pytest.approx(852.10)
    assert resultado["elevacao_media"] == pytest.approx(850.90)
    assert resultado["amplitude"] == pytest.approx(2.30)

def test_carregar_arquivo_de_exemplo():
    pontos = carregar_pontos("data/exemplos/pontos_exemplo.csv")
    assert len(pontos) == 4

def test_coluna_ausente_gera_erro(tmp_path):
    arquivo = tmp_path / "sem_elevacao.csv"
    arquivo.write_text("ponto,x,y\nP001,1,2\n")
    with pytest.raises(ValueError, match="elevacao"):
        carregar_pontos(arquivo)