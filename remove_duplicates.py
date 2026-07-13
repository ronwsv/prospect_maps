import pandas as pd

# Ler o arquivo CSV
file_path = r'c:\Users\ron\Documents\other\projects\prospect_maps\resultados_soro.csv'
df = pd.read_csv(file_path)

# Exibir informações iniciais
print(f"Total de linhas antes: {len(df)}")
print(f"Total de colunas: {len(df.columns)}")

# Remover duplicatas (mantém a primeira ocorrência)
df_unique = df.drop_duplicates()

# Exibir informações finais
print(f"Total de linhas após remover duplicatas: {len(df_unique)}")
print(f"Linhas removidas: {len(df) - len(df_unique)}")

# Salvar o arquivo sem duplicatas
df_unique.to_csv(file_path, index=False)

print(f"\nArquivo salvo com sucesso em: {file_path}")
