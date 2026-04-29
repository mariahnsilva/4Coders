import tkinter as tk
from tkinter import ttk
from tkinter import messagebox

# --- FUNÇÕES ---
def cadastrar_dado():
    # Pega os valores digitados nos campos
    nome = entry_nome.get()
    email = entry_email.get()

    # Verifica se os campos não estão vazios
    if nome == "" or email == "":
        messagebox.showwarning("Aviso", "Por favor, preencha todos os campos!")
        return

    # Insere os dados na lista (Treeview)
    tabela.insert("", tk.END, values=(nome, email))

    # Limpa os campos após o cadastro
    entry_nome.delete(0, tk.END)
    entry_email.delete(0, tk.END)

    # Coloca o foco de volta no campo de nome
    entry_nome.focus()

# --- CONFIGURAÇÃO DA JANELA PRINCIPAL ---
janela = tk.Tk()
janela.title("Sistema de Cadastro Simples")
janela.geometry("450x400")
janela.config(padx=20, pady=20)

# --- ÁREA DE ENTRADA DE DADOS (FORMULÁRIO) ---
# Rótulo e Campo para o Nome
label_nome = tk.Label(janela, text="Nome:", font=("Arial", 10))
label_nome.grid(row=0, column=0, sticky="w", pady=5)

entry_nome = tk.Entry(janela, width=35, font=("Arial", 10))
entry_nome.grid(row=0, column=1, pady=5)

# Rótulo e Campo para o E-mail
label_email = tk.Label(janela, text="E-mail:", font=("Arial", 10))
label_email.grid(row=1, column=0, sticky="w", pady=5)

entry_email = tk.Entry(janela, width=35, font=("Arial", 10))
entry_email.grid(row=1, column=1, pady=5)

# Botão de Cadastrar
botao_cadastrar = tk.Button(janela, text="Cadastrar", command=cadastrar_dado, bg="#4CAF50", fg="white", font=("Arial", 10, "bold"))
botao_cadastrar.grid(row=2, column=0, columnspan=2, pady=15, ipadx=20)

# --- ÁREA DE EXIBIÇÃO DE DADOS (LISTA) ---
# Definindo as colunas da tabela
colunas = ("nome", "email")
tabela = ttk.Treeview(janela, columns=colunas, show="headings", height=10)

# Formatando os cabeçalhos
tabela.heading("nome", text="Nome")
tabela.heading("email", text="E-mail")

# Formatando o tamanho das colunas
tabela.column("nome", width=150)
tabela.column("email", width=250)

# Posicionando a tabela na janela
tabela.grid(row=3, column=0, columnspan=2, pady=10)

# --- LOOP PRINCIPAL ---
# Inicia o aplicativo
janela.mainloop()