import tkinter as tk
from tkinter import messagebox

# Função para salvar os dados
def salvar_produto():
    nome = entry_nome.get()
    preco = entry_preco.get()
    quantidade = entry_quantidade.get()
    descricao = entry_descricao.get()

    if not nome or not preco or not quantidade:
        messagebox.showwarning("Erro", "Todos os campos obrigatórios devem ser preenchidos!")
        return

    # Aqui você pode salvar em um banco de dados ou arquivo.
    # Neste exemplo, vamos salvar os dados em um arquivo de texto.
    with open("produtos.txt", "a") as arquivo:
        arquivo.write(f"{nome},{preco},{quantidade},{descricao}\n")

    # Limpar os campos após salvar
    entry_nome.delete(0, tk.END)
    entry_preco.delete(0, tk.END)
    entry_quantidade.delete(0, tk.END)
    entry_descricao.delete(0, tk.END)

    messagebox.showinfo("Sucesso", "Produto cadastrado com sucesso!")

# Configuração da janela principal
root = tk.Tk()
root.title("Cadastro de Produtos")
root.geometry("400x350")

# Criando um Frame para organizar os widgets
frame = tk.Frame(root, padx=20, pady=20)
frame.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

# Título do formulário
titulo_label = tk.Label(frame, text="Cadastro de Produto", font=("Arial", 16))
titulo_label.grid(row=0, column=0, columnspan=2, pady=10)

# Nome do produto
nome_label = tk.Label(frame, text="Nome do Produto:")
nome_label.grid(row=1, column=0, padx=10, pady=5, sticky="e")
entry_nome = tk.Entry(frame, width=30)
entry_nome.grid(row=1, column=1, padx=10, pady=5)

# Preço do produto
preco_label = tk.Label(frame, text="Preço:")
preco_label.grid(row=2, column=0, padx=10, pady=5, sticky="e")
entry_preco = tk.Entry(frame, width=30)
entry_preco.grid(row=2, column=1, padx=10, pady=5)

# Quantidade do produto
quantidade_label = tk.Label(frame, text="Quantidade:")
quantidade_label.grid(row=3, column=0, padx=10, pady=5, sticky="e")
entry_quantidade = tk.Entry(frame, width=30)
entry_quantidade.grid(row=3, column=1, padx=10, pady=5)

# Descrição do produto
descricao_label = tk.Label(frame, text="Descrição:")
descricao_label.grid(row=4, column=0, padx=10, pady=5, sticky="e")
entry_descricao = tk.Entry(frame, width=30)
entry_descricao.grid(row=4, column=1, padx=10, pady=5)

# Botão para salvar o produto
botao_salvar = tk.Button(frame, text="Salvar Produto", font=("Arial", 12), command=salvar_produto)
botao_salvar.grid(row=5, column=0, columnspan=2, pady=15)

# Iniciar a interface
root.mainloop()
