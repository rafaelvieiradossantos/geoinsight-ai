# GeoInsight AI

Plataforma web para organizar e analisar dados de levantamentos topográficos, com apoio de Inteligência Artificial.

> **Status: em desenvolvimento.** O projeto está sendo construído por etapas. A lista abaixo mostra o que já funciona e o que está planejado.

## O que já funciona

- Leitura de arquivos CSV com pontos (código, X, Y e elevação)
- Validação das colunas obrigatórias
- Estatísticas de elevação: quantidade de pontos, mínima, máxima, média e amplitude
- Testes automatizados com pytest

## Planejado

- API com FastAPI
- Mapa interativo com Leaflet, com conversão de coordenadas (CRS) via pyproj
- Detecção de possíveis inconsistências nos dados
- Assistente de IA com Function Calling
- Banco de dados PostgreSQL/PostGIS e relatórios em PDF

## Como executar (Windows, PowerShell)

```
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m app.estatisticas
python -m pytest -v
```

## Exemplo de saída

```
quantidade_pontos: 4
elevacao_minima: 849.8
elevacao_maxima: 852.1
elevacao_media: 850.9
amplitude: 2.3
```

## Tecnologias

Python, pandas, pytest

## Limitações

Ferramenta de apoio à organização e análise de dados. Não substitui a validação técnica de um profissional habilitado.