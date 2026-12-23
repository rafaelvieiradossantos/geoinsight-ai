from pyproj import Transformer

from app.estatisticas import carregar_pontos

def converter_para_latlon(tabela, crs_origem):
    """Converte X e Y, no CRS informado, para latitude e longitude (WGS84)."""
    transformador = Transformer.from_crs(crs_origem, "EPSG:4326", always_xy=True)
    longitude, latitude = transformador.transform(
        tabela["x"].to_numpy(), tabela["y"].to_numpy()
    )
    resultado = tabela.copy()
    resultado["latitude"] = latitude
    resultado["longitude"] = longitude
    return resultado

if __name__ == "__main__":
    pontos = carregar_pontos("data/exemplos/pontos_exemplo.csv")
    print(converter_para_latlon(pontos, "EPSG:31983"))