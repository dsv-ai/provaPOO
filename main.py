from produto import Produto

# Aqui eu coloquei a lista dos produtos 
produtos = []

def listar_produtos():
    if not produtos:
        print("Nenhum produto cadastrado.")
        return
    
    print("\n=== Lista de Produtos ===")
    for p in produtos:
        print(p)

def encontrar_produto(nome):
    for p in produtos:
        if p.nome.lower() == nome.lower():
            return p
    return None


# Fiz o menu 
def menu():
    while True:
        print("\n===== MENU DO MERCADO =====")
        print("1 - Cadastrar produto")
        print("2 - Adicionar estoque")
        print("3 - Remover estoque")
        print("4 - Verificar validade")
        print("5 - Listar produtos")
        print("6 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            nome = input("Nome do produto: ")
            preco = float(input("Preço: "))
            estoque = int(input("Estoque inicial: "))
            validade = input("Validade (dd/mm/aaaa) ou deixe vazio: ")

            validade = validade if validade else None

            novo_produto = Produto(nome, preco, estoque, validade)
            produtos.append(novo_produto)

            print("✔ Produto cadastrado com sucesso!")

        elif opcao == "2":
            nome = input("Nome do produto: ")
            produto = encontrar_produto(nome)
            if produto:
                qtd = int(input("Quantidade a adicionar: "))
                produto.adicionar_estoque(qtd)
            else:
                print("❌ Produto não encontrado.")

        elif opcao == "3":
            nome = input("Nome do produto: ")
            produto = encontrar_produto(nome)
            if produto:
                qtd = int(input("Quantidade a remover: "))
                produto.remover_estoque(qtd)
            else:
                print("❌ Produto não encontrado.")

        elif opcao == "4":
            nome = input("Nome do produto: ")
            produto = encontrar_produto(nome)
            if produto:
                print(produto.verificar_valididade())
            else:
                print("❌ Produto não encontrado.")

        elif opcao == "5":
            listar_produtos()

        elif opcao == "6":
            print("Saindo...")
            break

        else:
            print("Opção inválida.")

if __name__ == "__main__":
    menu()
