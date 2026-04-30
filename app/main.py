import tkinter as tk
from model.ListaUserss import ModeloCadastro
from view.AppTkinter import JanelaPrincipal

if __name__ == "__main__":
    root = tk.Tk()
    
    # Instancia o Modelo
    modelo = ModeloCadastro()
    
    # Instancia a Visão passando o modelo
    app = JanelaPrincipal(root, modelo)
    
    root.mainloop()
