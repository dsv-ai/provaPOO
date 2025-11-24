# Ultimo Desafio 
# Criar uma classe Produto com os atributos: nome, preco, estoque.
# Criar Metodos para adcionar os seguintes intens abaixo.
#  Adcionar estoque 
#  remover estoque
#  verificar validade.
# sair 
# Criar uma lista de produtos e listar todos os produtos com seus detalhes. 
 
#menu de interacao com usuario para gerenciar mercados e produtos ** Opcional**

from datetime import datetime

class Produto:
    def __init__(self, nome, preco, estoque, validade=None):
        self.nome = nome
        self.preco = preco
        self.estoque = estoque
        self.validade = validade

    def adicionar_estoque(self, quantidade):
        if quantidade > 0:
            self.estoque += quantidade
            print(f"{quantidade} unidades adicionadas ao produto '{self.nome}'.")
        else:
            print("Quantidade inválida.")

    def remover_estoque(self, quantidade):
        if 0 < quantidade <= self.estoque:
            self.estoque -= quantidade
            print(f"{quantidade} unidades removidas do produto '{self.nome}'.")
        else:
            print("Quantidade inválida ou insuficiente no estoque.")

    def verificar_validade(self):
        if not self.validade:
            return "Produto sem validade cadastrada."
        data_val = datetime.strptime(self.validade, "%d/%m/%Y").date()
        hoje = datetime.today().date()

        if data_val >= hoje:
            return f"Produto válido até {self.validade}."
        else:
            return f"⚠ Produto vencido! (validade: {self.validade})"

    def __str__(self):
        return f"Nome: {self.nome} | Preço: R${self.preco:.2f} | Estoque: {self.estoque} | Validade: {self.validade or 'N/A'}"
