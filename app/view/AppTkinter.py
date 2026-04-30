import tkinter as tk
from tkinter import ttk, messagebox
from view.Campos_Aplicativo import FormularioUsuario

class JanelaPrincipal:
    def __init__(self, master, modelo):
        self.master = master
        self.modelo = modelo
        
        self.master.title("Sistema De Check-in - Hotel")
        self.master.geometry("600x500")
        self.master.configure(bg="#DEB887", padx=20, pady=20)

        # Instancia os campos (importados do outro arquivo da view)
        self.form = FormularioUsuario(self.master, "#DEB887", ("Arial", 11))
        self.form.pack(pady=10)

        # Botões
        btn_frame = tk.Frame(self.master, bg="#DEB887")
        btn_frame.pack(pady=10)

        tk.Button(btn_frame, text="Cadastrar", bg="#4CAF50", fg="white", command=self.cadastrar).pack(side="left", padx=5)
        tk.Button(btn_frame, text="Remover Selecionado", bg="#f44336", fg="white", command=self.remover).pack(side="left", padx=5)

        # Tabela
        self.tabela = ttk.Treeview(self.master, columns=("nome", "email", "cpf", "tel"), show="headings")
        self.tabela.heading("nome", text="Nome")
        self.tabela.heading("email", text="Email")
        self.tabela.heading("cpf", text="CPF")
        self.tabela.heading("tel", text="Telefone")
        self.tabela.column("cpf", width=100)
        self.tabela.pack(fill="both", expand=True)

    def cadastrar(self):
        dados = self.form.obter_valores()
        try:
            novo_reg = self.modelo.adicionar_registro(*dados)
            self.tabela.insert("", "end", values=novo_reg)
            self.form.limpar()
        except ValueError as e:
            messagebox.showwarning("Erro", str(e))

    def remover(self):
        item_sel = self.tabela.selection()
        if not item_sel:
            return
        
        indice = self.tabela.index(item_sel[0])
        self.modelo.remover_registro(indice)
        self.tabela.delete(item_sel)