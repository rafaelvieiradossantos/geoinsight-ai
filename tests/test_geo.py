import pandas as pd

from app.geo import converter_para_latlon

def test_converte_utm_23s_para_latlon():
    tabela = pd.DataFrame({
        "ponto": ["P001"],
        "x": [610000.0],
        "y": [7790000.0],
        "elevacao": [850.5],
    })
    resultado = converter_para_latlon(tabela, "EPSG:31983")
    assert -20.5 < resultado.loc[0, "latitude"] < -19.5
    assert -44.5 < resultado.loc[0, "longitude"] < -43.5