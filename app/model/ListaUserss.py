class ModeloCadastro:
    def __init__(self):
        # Lista que armazena os dados em memória
        self.dados = []

    def adicionar_registro(self, nome, email, cpf, telefone):
        if not nome or not email or not cpf or not telefone:
            raise ValueError("Todos os campos são obrigatórios!")
        
        registro = (nome, email, cpf, telefone)
        self.dados.append(registro)
        return registro

    def remover_registro(self, indice):
        if 0 <= indice < len(self.dados):
            return self.dados.pop(indice)