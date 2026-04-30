import tkinter as tk
class FormularioUsuario(tk.Frame):
    def __init__(self, master, cor_fundo, fonte):
        super().__init__(master, bg=cor_fundo)
        
        # Nome
        tk.Label(self, text="Nome:", bg=cor_fundo, font=fonte).grid(row=0, column=0, sticky="w", pady=5)
        self.ent_nome = tk.Entry(self, width=30, font=fonte)
        self.ent_nome.grid(row=0, column=1, pady=5)

        # Email
        tk.Label(self, text="E-mail:", bg=cor_fundo, font=fonte).grid(row=1, column=0, sticky="w", pady=5)
        self.ent_email = tk.Entry(self, width=30, font=fonte)
        self.ent_email.grid(row=1, column=1, pady=5)

        # CPF
        tk.Label(self, text="CPF:", bg=cor_fundo, font=fonte).grid(row=2, column=0, sticky="w", pady=5)
        self.ent_cpf = tk.Entry(self, width=30, font=fonte)
        self.ent_cpf.grid(row=2, column=1, pady=5)

        # Telefone
        tk.Label(self, text="Telefone:", bg=cor_fundo, font=fonte).grid(row=3, column=0, sticky="w", pady=5)
        self.ent_tel = tk.Entry(self, width=30, font=fonte)
        self.ent_tel.grid(row=3, column=1, pady=5)

    def obter_valores(self):
        return (self.ent_nome.get(), self.ent_email.get(), self.ent_cpf.get(), self.ent_tel.get())

    def limpar(self):
        self.ent_nome.delete(0, tk.END)
        self.ent_email.delete(0, tk.END)
        self.ent_cpf.delete(0, tk.END)
        self.ent_tel.delete(0, tk.END)
        self.ent_nome.focus()
