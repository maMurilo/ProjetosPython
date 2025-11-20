import pandas as pd
import json

# Ler arquivo Excel ou CSV
# Substitua o caminho conforme o nome do seu arquivo
df = pd.read_excel(r'C:\AnaLucia\razÃo estoques 0116.xlsx','Totalizadores da Conta')  
# ou: df = pd.read_csv(r'C:\Caminho\seuarquivo.csv')
print(df.head())

# Garantir nomes de colunas consistentes
# df.columns = ['Conta', 'TIPO']

# Criar o dicionário
dicionario = dict(zip(df['Conta'], df['TIPO']))

# Exibir resultado
print(dicionario)


with open('dicionario_codigos.json', 'w', encoding='utf-8') as f:
    json.dump(dicionario, f, ensure_ascii=False, indent=4)