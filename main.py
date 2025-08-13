
import time
import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.options import Options
import re


# Configurações
PALAVRA_CHAVE = "salão de beleza"  # Altere para a palavra-chave desejada
CIDADE = "São Paulo"         # Altere para a cidade desejada
BAIRRO = "São Miguel Paulista"                  # Altere para o bairro desejado ou deixe vazio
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


    # Carrega contatos já salvos para evitar repetições
    try:
        df_existente = pd.read_csv('resultados.csv')
        contatos_existentes = set(df_existente['telefone'].dropna().astype(str))
        nomes_enderecos_existentes = set((str(n).strip().lower(), str(e).strip().lower()) for n, e in zip(df_existente['nome'], df_existente['endereco']))
    except Exception:
        contatos_existentes = set()
        nomes_enderecos_existentes = set()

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
                nome = driver.find_element(By.CSS_SELECTOR, 'h1.DUwDvf').text.strip()
                try:
                    telefone = driver.find_element(By.CSS_SELECTOR, 'button[data-tooltip*="telefone"]').get_attribute('aria-label')
                    telefone = re.sub(r'[^\d()+-]', '', telefone)
                except:
                    telefone = ''
                try:
                    endereco = driver.find_element(By.CSS_SELECTOR, 'button[data-item-id="address"]').text.strip()
                except:
                    endereco = ''
                numero, whatsapp = extrair_numero_whatsapp(telefone)
                # Filtra pelo bairro se informado
                if BAIRRO.strip():
                    bairro_normalizado = BAIRRO.strip().lower().replace('ã','a').replace('á','a').replace('é','e').replace('í','i').replace('ó','o').replace('ú','u').replace('ç','c')
                    endereco_normalizado = endereco.lower().replace('ã','a').replace('á','a').replace('é','e').replace('í','i').replace('ó','o').replace('ú','u').replace('ç','c')
                    if bairro_normalizado not in endereco_normalizado:
                        continue
                # Verifica se já existe pelo telefone ou pelo par nome/endereço
                if (numero and numero in contatos_existentes) or ((nome.lower(), endereco.lower()) in nomes_enderecos_existentes):
                    continue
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

    # Salva resultados novos junto com os antigos, sem duplicar
    if resultados:
        try:
            df_existente = pd.read_csv('resultados.csv')
            df_novos = pd.DataFrame(resultados)
            df_final = pd.concat([df_existente, df_novos], ignore_index=True).drop_duplicates()
            df_final.to_csv('resultados.csv', index=False)
        except Exception:
            pd.DataFrame(resultados).drop_duplicates().to_csv('resultados.csv', index=False)
    driver.quit()
    print('Busca finalizada. Resultados salvos em resultados.csv')
    driver.quit()
    print('Busca finalizada. Resultados salvos em resultados.csv')

if __name__ == "__main__":
    main()
