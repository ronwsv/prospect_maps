import pandas as pd
from main import extrair_numero_whatsapp

def teste_extração_whatsapp():
    """Testa a função de extração de WhatsApp com diversos formatos"""
    
    casos_teste = [
        "11949556369",
        "(11) 94955-6369", 
        "+55 11 94955-6369",
        "11 94955-6369",
        "5511949556369",
        "+5511949556369",
        "119495563699",  # muito longo
        "1194955636",    # muito curto
        "21987654321",   # RJ
        "",              # vazio
        None             # None
    ]
    
    print("=== TESTE DE EXTRAÇÃO DE WHATSAPP ===\n")
    
    for caso in casos_teste:
        numero, whatsapp = extrair_numero_whatsapp(caso)
        status = "OK" if whatsapp else "X"
        print(f"{status} Input: '{caso}' -> Numero: '{numero}', WhatsApp: '{whatsapp}'")
    
    print("\n=== TESTE DE LEITURA DO CSV ===\n")
    
    try:
        df = pd.read_csv('resultados.csv')
        total = len(df)
        com_whatsapp = len(df[df['whatsapp'] != ''])
        
        print(f"Total de registros: {total}")
        print(f"Com WhatsApp válido: {com_whatsapp}")
        print(f"Sem WhatsApp: {total - com_whatsapp}")
        
        if com_whatsapp > 0:
            print(f"\nPrimeiros 3 registros com WhatsApp:")
            primeiros = df[df['whatsapp'] != ''].head(3)
            for _, row in primeiros.iterrows():
                print(f"- {row['nome']}: {row['telefone']} ({row['whatsapp']})")
        
        print(f"\nColunas do arquivo: {list(df.columns)}")
        
    except Exception as e:
        print(f"Erro ao ler CSV: {e}")
    
    print("\n=== CONFIGURAÇÃO ATUAL ===\n")
    import main
    print(f"Palavra-chave: {main.PALAVRA_CHAVE}")
    print(f"Cidade: {main.CIDADE}")
    print(f"Bairro: {main.BAIRRO}")
    print(f"Número de páginas: {main.NUM_PAGINAS}")

if __name__ == "__main__":
    teste_extração_whatsapp()