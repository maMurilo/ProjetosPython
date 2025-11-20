import pandas as pd
import tkinter as tk
from tkinter import ttk
from tkinter import filedialog, messagebox
from tratar_kardex import tratar_kardex
from tratar_razao import tratar_razao
import os

def consolidar(kardex_path, razao_path,pasta_saida):
    df_kardex = tratar_kardex(kardex_path)
    df_razao = tratar_razao(razao_path)

    # normaliza nomes
    df_kardex.columns = [c.strip().lower() for c in df_kardex.columns]
    df_razao.columns = [c.strip().lower() for c in df_razao.columns]



    df_final = pd.merge(df_kardex, df_razao, on='chave', how="outer", suffixes=("_kardex", "_razao"))
    
    df_final['Consiliacao Debito']=df_final['vlr entrada kardex'].fillna(0)-df_final['debito'].fillna(0)
    df_final['Consiliacao Credito']=df_final['vlr saida kardex'].fillna(0)-df_final['credito'].fillna(0)

    df_final.to_excel("consolidado.xlsx", index=False)

    # --- Selecionar pasta de saída ---
    nome_saida = os.path.join(pasta_saida, "consolidado.xlsx")
    df_final.to_excel(nome_saida, index=False)


    return 'Teste','Teste2'


# === INTERFACE ===

def selecionar_arquivo(entry, titulo, tipos):
    caminho = filedialog.askopenfilename(title=titulo, filetypes=tipos)
    if caminho:
        entry.delete(0, tk.END)
        entry.insert(0, caminho)

def executar_consolidacao():
    kardex_path = entrada_kardex.get().strip()
    razao_path = entrada_razao.get().strip()

    if not kardex_path or not razao_path:
        messagebox.showwarning("Atenção", "Selecione ambos os arquivos antes de consolidar.")
        return

    pasta_saida = filedialog.askdirectory(title="Selecione a pasta para salvar o arquivo consolidado")
    if not pasta_saida:
        messagebox.showwarning("Atenção", "Nenhuma pasta selecionada. Operação cancelada.")
        return 

    try:
        progresso['value'] = 0
        etapa_label.config(text="Iniciando consolidação...")
        janela.update_idletasks()

        # Etapa 1 - Ler Kardex
        progresso['value'] = 1
        etapa_label.config(text="Lendo arquivo Kardex...")
        janela.update_idletasks()
        df_kardex = tratar_kardex(kardex_path)

        # Etapa 2 - Ler Razão
        progresso['value'] = 2
        etapa_label.config(text="Lendo arquivo Razão Contábil...")
        janela.update_idletasks()
        df_razao = tratar_razao(razao_path)

        # Etapa 3 - Normalização
        progresso['value'] = 3
        etapa_label.config(text="Normalizando colunas...")
        janela.update_idletasks()
        df_kardex.columns = [c.strip().lower() for c in df_kardex.columns]
        df_razao.columns = [c.strip().lower() for c in df_razao.columns]

        # Etapa 4 - Consolidação
        progresso['value'] = 4
        etapa_label.config(text="Consolidando dados...")
        janela.update_idletasks()
        df_final = pd.merge(df_kardex, df_razao, on='chave', how="outer", suffixes=("_kardex", "_razao"))
        df_final['Consiliacao Debito'] = df_final['vlr entrada kardex'].fillna(0) - df_final['debito'].fillna(0)
        df_final['Consiliacao Credito'] = df_final['vlr saida kardex'].fillna(0) - df_final['credito'].fillna(0)

        # Etapa 5 - Exportação
        progresso['value'] = 5
        etapa_label.config(text="Salvando arquivo final...")
        janela.update_idletasks()
        nome_saida = os.path.join(pasta_saida, "consolidado.xlsx")
        df_final.to_excel(nome_saida, index=False)

        etapa_label.config(text="Concluído com sucesso!")
        messagebox.showinfo("Sucesso", f"Arquivo consolidado gerado com sucesso:\n\n{nome_saida}")
        janela.destroy()

    except Exception as e:
        messagebox.showerror("Erro", f"Ocorreu um erro durante a consolidação:\n{e}")
        progresso['value'] = 0
        etapa_label.config(text="Erro na consolidação.")


janela = tk.Tk()
janela.title("Consolidador Kardex + Razão Contábil")
janela.geometry("540x360")
janela.resizable(False, False)

tk.Label(janela, text="Consolidador Kardex + Razão Contábil", font=("Segoe UI", 14, "bold")).pack(pady=10)

# Kardex XML
frame_kardex = tk.Frame(janela)
frame_kardex.pack(pady=5, fill="x", padx=20)
tk.Label(frame_kardex, text="Arquivo Kardex (XML):").pack(side="left")
entrada_kardex = tk.Entry(frame_kardex, width=45)
entrada_kardex.pack(side="left", padx=5)
tk.Button(frame_kardex, text="Procurar",
          command=lambda: selecionar_arquivo(entrada_kardex, "Selecione o Kardex XML", [("Arquivos XML", "*.xml")])
          ).pack(side="left")

# Razão
frame_razao = tk.Frame(janela)
frame_razao.pack(pady=5, fill="x", padx=20)
tk.Label(frame_razao, text="Arquivo Razão (Excel/CSV):").pack(side="left")
entrada_razao = tk.Entry(frame_razao, width=45)
entrada_razao.pack(side="left", padx=5)
tk.Button(frame_razao, text="Procurar",
          command=lambda: selecionar_arquivo(entrada_razao, "Selecione o Razão Contábil", [("Arquivos Excel/CSV", "*.xlsx *.xls *.csv")])
          ).pack(side="left")

tk.Button(janela, text="Consolidar", command=executar_consolidacao,
          bg="#0078D7", fg="white", font=("Segoe UI", 10, "bold"), height=2).pack(pady=20)


progresso = ttk.Progressbar(janela, orient="horizontal", length=400, mode="determinate", maximum=5)
progresso.pack(pady=10)
etapa_label = tk.Label(janela, text="Aguardando...", font=("Segoe UI", 10))
etapa_label.pack()
janela.mainloop()

