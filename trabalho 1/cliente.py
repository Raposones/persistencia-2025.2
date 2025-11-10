import servidor

class Cliente:
    def __init__(self):
        # Inicializa o servidor
        servidor.inicializar_csv()
        print("Cliente iniciado com sucesso!\n")

    def exibir_menu(self):
        print("\n=== Menu ===")
        print("1. Listar todos os produtos")
        print("2. Buscar produto por ID")
        print("3. Buscar produtos por nome")
        print("4. Buscar produtos por faixa de preço")
        print("5. Ver estatísticas dos produtos")
        print("6. Adicionar novo produto")
        print("0. Sair")

    def formatar_produto(self, produto):
        return f"ID: {produto['id']} - {produto['nome']} - R$ {produto['preco']:.2f}"

    def listar_produtos(self):
        print("\n=== Lista de Produtos ===")
        produtos = servidor.ler_produtos()
        if produtos:
            for produto in produtos:
                print(self.formatar_produto(produto))
        else:
            print("Nenhum produto cadastrado.")

    def buscar_por_id(self):
        try:
            id_busca = int(input("\nDigite o ID do produto: "))
            produtos = servidor.ler_produtos()
            produto = next((p for p in produtos if p['id'] == id_busca), None)
            
            print("\n=== Resultado da Busca ===")
            if produto:
                print(self.formatar_produto(produto))
            else:
                print(f"Produto com ID {id_busca} não encontrado.")
        except ValueError:
            print("Erro: O ID deve ser um número inteiro.")

    def buscar_por_nome(self):
        nome = input("\nDigite o nome ou parte do nome do produto: ").lower()
        produtos = servidor.ler_produtos()
        produtos_encontrados = [p for p in produtos if nome in p['nome'].lower()]

        print("\n=== Resultados da Busca ===")
        if produtos_encontrados:
            for produto in produtos_encontrados:
                print(self.formatar_produto(produto))
        else:
            print("Nenhum produto encontrado com esse nome.")

    def buscar_por_faixa_preco(self):
        try:
            preco_min = float(input("\nDigite o preço mínimo: "))
            preco_max = float(input("Digite o preço máximo: "))
            
            if preco_min > preco_max:
                preco_min, preco_max = preco_max, preco_min

            produtos = servidor.ler_produtos()
            produtos_encontrados = [p for p in produtos if preco_min <= p['preco'] <= preco_max]

            print(f"\n=== Produtos entre R$ {preco_min:.2f} e R$ {preco_max:.2f} ===")
            if produtos_encontrados:
                for produto in produtos_encontrados:
                    print(self.formatar_produto(produto))
            else:
                print("Nenhum produto encontrado nesta faixa de preço.")
        except ValueError:
            print("Erro: Os preços devem ser números válidos.")

    def ver_estatisticas(self):
        print("\n=== Estatísticas dos Produtos ===")
        
        media = servidor.media_precos()
        print(f"Média de preços: R$ {media:.2f}")

        mais_caro = servidor.produto_mais_caro()
        if mais_caro:
            print(f"Produto mais caro: {mais_caro['nome']} - R$ {mais_caro['preco']:.2f}")

        mais_barato = servidor.produto_mais_barato()
        if mais_barato:
            print(f"Produto mais barato: {mais_barato['nome']} - R$ {mais_barato['preco']:.2f}")

        print("\nProdutos acima da média de preço:")
        for produto in servidor.produtos_acima_media():
            print(self.formatar_produto(produto))

        print("\nProdutos abaixo da média de preço:")
        for produto in servidor.produtos_abaixo_media():
            print(self.formatar_produto(produto))

    def adicionar_produto(self):
        print("\n=== Adicionar Novo Produto ===")
        try:
            produtos = servidor.ler_produtos()
            ids_existentes = {p['id'] for p in produtos}
            
            # Encontra o próximo ID disponível
            proximo_id = 1
            while proximo_id in ids_existentes:
                proximo_id += 1
            
            print(f"ID sugerido: {proximo_id}")
            id_str = input("Digite o ID do produto (Enter para usar o sugerido): ")
            id_produto = int(id_str) if id_str.strip() else proximo_id

            if id_produto in ids_existentes:
                print("Erro: Este ID já está em uso.")
                return

            nome = input("Digite o nome do produto: ")
            if not nome.strip():
                print("Erro: O nome não pode ficar em branco.")
                return

            preco_str = input("Digite o preço do produto: ")
            preco = float(preco_str.replace('R$', '').replace(',', '.').strip())
            if preco <= 0:
                print("Erro: O preço deve ser maior que zero.")
                return

            servidor.adicionar_produto(id_produto, nome, preco)
            print(f"\nProduto adicionado com sucesso:\nID: {id_produto} - {nome} - R$ {preco:.2f}")

        except ValueError as e:
            print(f"Erro ao adicionar produto: {str(e)}")

    def executar(self):
        while True:
            self.exibir_menu()
            opcao = input("\nEscolha uma opção: ")

            if opcao == '0':
                print("\nEncerrando o programa...")
                break
            elif opcao == '1':
                self.listar_produtos()
            elif opcao == '2':
                self.buscar_por_id()
            elif opcao == '3':
                self.buscar_por_nome()
            elif opcao == '4':
                self.buscar_por_faixa_preco()
            elif opcao == '5':
                self.ver_estatisticas()
            elif opcao == '6':
                self.adicionar_produto()
            else:
                print("\nOpção inválida. Por favor, tente novamente.")

            input("\nPressione Enter para continuar...")


if __name__ == "__main__":
    try:
        cliente = Cliente()
        cliente.executar()
    except KeyboardInterrupt:
        print("\n\nPrograma encerrado pelo usuário.")
    except Exception as e:
        print(f"\nErro inesperado: {str(e)}")
