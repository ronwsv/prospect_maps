
import time
import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.options import Options
import re


# Configurações
PALAVRA_CHAVE = "barbearia"  # Altere para a palavra-chave desejada
CIDADE = "São Paulo"         # Altere para a cidade desejada
BAIRRO = "vila joaniza"                  # Altere para o bairro desejado ou deixe vazio
NUM_PAGINAS = 10             # Quantidade de "rolagens" para buscar mais resultados

def extrair_numero_whatsapp(telefone):
    # Extrai apenas dígitos e monta link do WhatsApp se válido
    numero = re.sub(r'\D', '', telefone)
    if 11 <= len(numero) <= 15:
        return numero, f"https://wa.me/{numero}"
    return '', ''

def main():
    chrome_options = Options()
    chrome_options.add_argument('--headless')
    chrome_options.add_argument('--disable-gpu')
    chrome_options.add_argument('--window-size=1920,1080')

    driver = webdriver.Chrome(options=chrome_options)
    busca = f"{PALAVRA_CHAVE} {BAIRRO} {CIDADE}".strip().replace("  ", " ")
    url = f"https://www.google.com/maps/search/{'+'.join(busca.split())}"
    driver.get(url)
    time.sleep(5)

    resultados = []
    visitados = set()

    for _ in range(NUM_PAGINAS):
        estabelecimentos = driver.find_elements(By.CSS_SELECTOR, 'a.hfpxzc')
        for est in estabelecimentos:
            link = est.get_attribute('href')
            if link in visitados:
                continue
            visitados.add(link)
            try:
                driver.execute_script("arguments[0].click();", est)
                time.sleep(2)
                nome = driver.find_element(By.CSS_SELECTOR, 'h1.DUwDvf').text
                try:
                    telefone = driver.find_element(By.CSS_SELECTOR, 'button[data-tooltip*="telefone"]').get_attribute('aria-label')
                    telefone = re.sub(r'[^\d()+-]', '', telefone)
                except:
                    telefone = ''
                try:
                    endereco = driver.find_element(By.CSS_SELECTOR, 'button[data-item-id="address"]').text
                except:
                    endereco = ''
                numero, whatsapp = extrair_numero_whatsapp(telefone)
                resultados.append({
                    'nome': nome,
                    'endereco': endereco,
                    'telefone': numero,
                    'whatsapp': whatsapp
                })
            except Exception as e:
                continue
        driver.find_element(By.TAG_NAME, 'body').send_keys(Keys.END)
        time.sleep(3)

    pd.DataFrame(resultados).drop_duplicates().to_csv('resultados.csv', index=False)
    driver.quit()
    print('Busca finalizada. Resultados salvos em resultados.csv')

if __name__ == "__main__":
    main()
