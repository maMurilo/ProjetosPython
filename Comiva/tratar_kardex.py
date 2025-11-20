import xml.etree.ElementTree as ET
import pandas as pd
from openpyxl import Workbook
import re


def tratar_kardex(caminho_arquivo):
    # Caminho do arquivo XML do Excel
    # caminho_xml = r"C:\AnaLucia\kardex 0123.xml"
    # ARQ_SAIDA = r"C:\AnaLucia\TesteArquivo_filtrado_stream.xlsx"

    # Faz o parse do XML
    tree = ET.parse(caminho_arquivo)
    root = tree.getroot()

    # Define namespace do Excel XML
    ns = {'ss': 'urn:schemas-microsoft-com:office:spreadsheet'}

    # Extrai as linhas
    rows = root.findall('.//ss:Row', ns)

    dados = []
    for row in rows:
        cells = [cell.find('ss:Data', ns).text if cell.find('ss:Data', ns) is not None else '' for cell in row.findall('ss:Cell', ns)]
        dados.append(cells)

    # Cria o DataFrame bruto
    df = pd.DataFrame(dados)


    # === Usa a 7ª linha (índice 6) como cabeçalho ===
    df.columns = df.iloc[3]           # define linha 7 como cabeçalho
    df = df.drop(index=range(0, 4))   # remove as linhas anteriores ao cabeçalho
    df = df.reset_index(drop=True)    # reorganiza o índice

    def tornar_colunas_unicas_com_replace(cols, base="Coluna"):
        """
        - Substitui cabeçalhos problemáticos por 'Coluna':
            * '| |' (ou variações com espaços)
            * vazio
            * None / NaN
        - Garante unicidade adicionando sufixos _1, _2, ...
        """
        vistos = {}
        novas = []
        for c in cols:
            # normaliza tipo
            if pd.isna(c):
                nome = base
            else:
                nome = str(c).strip()

            # replace específico para '| |' (e variações com espaços)
            if re.fullmatch(r'\s*\|\s*\|\s*', nome) or nome == "" or nome.lower() == "none":
                nome = base

            # garante unicidade
            if nome in vistos:
                vistos[nome] += 1
                nome = f"{nome}_{vistos[nome]}"
            else:
                vistos[nome] = 0

            novas.append(nome)
        return novas

    df.columns = tornar_colunas_unicas_com_replace(df.columns)




    # === Remove linhas que contenham "OPERACAO DATA" na primeira coluna ===
    primeira_coluna = df.columns[0]  # obtém o nome real da primeira coluna
    df = df[~df["OPERACAO DATA"].astype(str).str.contains("OPERACAO DATA", case=False, na=False)]


    # === Remove linhas onde a 7ª coluna esteja vazia ou None ===
    coluna_alvo = df.columns[7]  # 7ª coluna → índice 6
    df = df[~(df[coluna_alvo].isna() |  df[coluna_alvo].astype(str).str.strip().isin(["", "None", "| |"])  # vazios, 'None', '|', '| |'
        )
    ]




    # Cria uma coluna auxiliar com o código apenas nas linhas onde 'OPERACAO DATA' == 'Codigo:'
    df['CODIGO'] = df.apply(lambda row: row['ARM.'] if str(row['OPERACAO DATA']).strip().lower() == 'codigo:' else None, axis=1)

    # Agora preenche para baixo (propaga o código até encontrar o próximo 'Codigo:')
    df['CODIGO'] = df['CODIGO'].ffill()



    # Cria uma coluna auxiliar com o código apenas nas linhas onde 'OPERACAO DATA' == 'Codigo:'
    df['TIPO PRODUTO'] = df.apply(lambda row: row['Coluna_1'] if str(row['OPERACAO DATA']).strip().lower() == 'codigo:' else None, axis=1)

    # Agora preenche para baixo (propaga o código até encontrar o próximo 'Codigo:')
    df['TIPO PRODUTO'] = df['TIPO PRODUTO'].ffill()



    # === Remove linhas que contenham "OPERACAO DATA" na primeira coluna ===
    primeira_coluna = df.columns[0]  # obtém o nome real da primeira coluna
    df = df[~df["OPERACAO DATA"].astype(str).str.contains("Codigo", case=False, na=False)]


    df['DOCUMENTO NUMERO'] = df.apply(
        lambda row: row['CODIGO'] if ('RE' in row['C.F'] or 'DE' in row['C.F']) else row['DOCUMENTO NUMERO'],
        axis=1
    )


    df = df.rename(columns={
        'TIPO PRODUTO':'Tipo Movimento',
        'DOCUMENTO NUMERO':'Documento',
        'ENTRADAS CUSTO TOTAL':'Vlr Entrada Kardex',
        'SAIDAS CUSTO TOTAL':'Vlr Saida Kardex'    

    })


    # Converter valores para numéricos (caso venham como texto do Excel)
    df['Vlr Entrada Kardex'] = pd.to_numeric(df['Vlr Entrada Kardex'], errors='coerce')
    df['Vlr Saida Kardex'] = pd.to_numeric(df['Vlr Saida Kardex'], errors='coerce')



    df["chave"] = df["Documento"].astype(str).str.strip() + "_" + df["Tipo Movimento"].astype(str).str.strip()



    # Agrupar e somar
    df = df.groupby(['chave','Documento', 'Tipo Movimento'], as_index=False)[['Vlr Entrada Kardex', 'Vlr Saida Kardex']].sum()





    # === Salvar se quiser ===
    # === Escrita eficiente (streaming) ===
    wb = Workbook(write_only=True)
    ws = wb.create_sheet(title="Dados")

    # Cabeçalho
    ws.append(list(df.columns))

    # # Linhas (rápido e econômico em RAM)
    # for row in df.itertuples(index=False, name=None):
    #     ws.append(row)

    # wb.save()

    return df

