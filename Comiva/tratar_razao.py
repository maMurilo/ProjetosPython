import pandas as pd
from openpyxl import Workbook
import re
import json
import sys
import os

def tratar_razao(caminho_arquivo):
  

    guia = 'Lançamentos Contábeis'

    # Carregar apenas essa guia
    df = pd.read_excel(caminho_arquivo, sheet_name=guia)


    # === Usa a 7ª linha (índice 6) como cabeçalho ===
    df.columns = df.iloc[0]           # define linha 7 como cabeçalho
    df = df.drop(index=range(0, 1))   # remove as linhas anteriores ao cabeçalho
    df = df.reset_index(drop=True)    # reorganiza o índice



    # Função para extrair apenas números
    def extrair_codigo(texto):
        texto = str(texto)
        
        # Caso tenha barra, pega o que vem depois dela
        match_barra = re.search(r'/(\d+)', texto)
        if match_barra:
            return match_barra.group(1)
        
        # Caso contrário, pega o primeiro grupo de números encontrado
        match_numeros = re.findall(r'\d+', texto)
        if match_numeros:
            return ''.join(match_numeros)
        
        # Se não encontrar nada
        return None

    # --- Opção 1: usar apply (mais eficiente)
    df['Documento'] = df['HISTORICO'].apply(extrair_codigo)


    def recurso_absoluto(relativo):
        """Retorna o caminho correto, seja executando como .py ou como .exe"""
        if hasattr(sys, '_MEIPASS'):
            # Quando o script estiver rodando dentro do .exe (bundle do PyInstaller)
            return os.path.join(sys._MEIPASS, relativo)
        else:
            # Durante desenvolvimento (rodando como .py)
            return os.path.join(os.path.abspath("."), relativo)

    caminho = recurso_absoluto('dicionario_codigos.json')

    with open(caminho, 'r', encoding='utf-8') as f:
        dicionario = json.load(f)


    # Converter em DataFrame
    df2 = pd.DataFrame(list(dicionario.items()), columns=['codigo', 'sigla'])



    df = pd.merge(df, df2, left_on='CONTA',right_on='codigo',  how='left')


    # Substituir espaços em branco por NaN (caso existam)
    df['LOTE/SUB/DOC/LINHA'] = df['LOTE/SUB/DOC/LINHA'].replace(r'^\s*$', pd.NA, regex=True)

    # Remover linhas onde essa coluna está vazia
    df = df.dropna(subset=['LOTE/SUB/DOC/LINHA'])

    df = df.rename(columns={
    'sigla':'Tipo Movimento'

    })

    # Converter valores para numéricos (caso venham como texto do Excel)
    df['DEBITO'] = pd.to_numeric(df['DEBITO'], errors='coerce')
    df['CREDITO'] = pd.to_numeric(df['CREDITO'], errors='coerce')



    df["chave"] = df["Documento"].astype(str).str.strip() + "_" + df["Tipo Movimento"].astype(str).str.strip()


    # Agrupar e somar
    df = df.groupby(['chave','Documento', 'Tipo Movimento','CONTA'], as_index=False)[['DEBITO', 'CREDITO']].sum()




    wb = Workbook(write_only=True)
    ws = wb.create_sheet(title="Dados")

    # Cabeçalho
    ws.append(list(df.columns))

    # Linhas (rápido e econômico em RAM)
    # for row in df.itertuples(index=False, name=None):
    #     ws.append(row)

    # wb.save()

    return df