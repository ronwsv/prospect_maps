# prospect_maps

Este projeto é um robô em Python para buscar estabelecimentos no Google Maps por palavra-chave e coletar informações de contato (nome, telefone/WhatsApp) e salvar em CSV.

## Como funciona
- Automatiza buscas no Google Maps usando Selenium
- Extrai nome do estabelecimento e telefone
- Salva os dados em um arquivo CSV

## Requisitos
- Python 3.8+
- Google Chrome
- ChromeDriver compatível com sua versão do Chrome
- Instalar dependências: `pip install -r requirements.txt`

## Uso
1. Edite o script para definir a palavra-chave de busca
2. Execute: `python main.py`
3. Os resultados serão salvos em `resultados.csv`

> **Nota:** O número do WhatsApp é o mesmo telefone, se disponível. O nome do dono raramente está disponível no Google Maps.
