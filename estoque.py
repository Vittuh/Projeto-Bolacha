filename = "atv.txt"

while True:
    print("== Sistema de cadastro ==")
    print("1. Adicionar bolacha")
    print("2. Listar bolachas")
    print("3. Editar bolacha")
    print("4. Deletar bolacha")
    print("5. buscar bolacha")
    print("6. Sair")

    opcao = input("Digite a opção desejada (1-6): ")

    if opcao == "1":
        print("Nova bolacha\n")
        nome = input("Marca: ")
        try:
            quantidade = int(input("Digite a quantidade: "))
        except ValueError:
            print("Digite um número válido para a quantidade.")
            continue
        sabor = input("Digite o sabor: ")
        while True:
            try:
                codigo = int(input("Digite um código para a bolacha: "))
            except ValueError:
                print("Digite um código válido.")
                continue
            try:
                with open(filename, "r", encoding="utf-8") as arquivo:
                    codigos_existentes = [linha.strip().split(",")[3] for linha in arquivo.readlines()]
            except FileNotFoundError:
                codigos_existentes = []

            if str(codigo) in codigos_existentes:
                print("Código já existe! Digite um novo código.")
            else:
                break

        with open(filename, "a", encoding="utf-8") as arquivo:
            arquivo.write(f"{nome},{quantidade},{sabor},{codigo}\n")
        print("Bolacha adicionada com sucesso!")

    elif opcao == "2":
        print("A lista é:\n")
        try:
            with open(filename, "r", encoding="utf-8") as arquivo:
                total_linhas = arquivo.readlines()
        except FileNotFoundError:
            total_linhas = []
        if total_linhas:
            for i, linha in enumerate(total_linhas, 1):
                conteudo = linha.strip().split(",")
                print(f"{i} - Produto: {conteudo[0]}, Quantidade: {conteudo[1]}, Sabor: {conteudo[2]}, Código: {conteudo[3]}")
        else:
            print("Nenhuma bolacha cadastrada.")

    elif opcao == "3":
        print("Editar bolacha")
        codigo_editar = input("Digite o código da bolacha que deseja editar: ")
        try:
            with open(filename, "r", encoding="utf-8") as arquivo:
                total_linhas = arquivo.readlines()
        except FileNotFoundError:
            total_linhas = []
        novas_linhas = []
        encontrado = False

        for linha in total_linhas:
            conteudo = linha.strip().split(",")
            if codigo_editar == conteudo[3]:
                print(f"Editando bolacha: {conteudo[0]}, quantidade: {conteudo[1]}, sabor: {conteudo[2]}, código: {conteudo[3]}")
                novo_nome = input("Nova marca (deixe vazio para manter): ")
                novo_quantidade = input("Nova quantidade (deixe vazio para manter): ")
                novo_sabor = input("Novo sabor (deixe vazio para manter): ")

                if novo_nome == "":
                    novo_nome = conteudo[0]
                if novo_quantidade == "":
                    novo_quantidade = conteudo[1]
                if novo_sabor == "":
                    novo_sabor = conteudo[2]

                novas_linhas.append(f"{novo_nome},{novo_quantidade},{novo_sabor},{conteudo[3]}\n")
                encontrado = True
            else:
                novas_linhas.append(linha)
        if encontrado:
            with open(filename, "w", encoding="utf-8") as arquivo:
                arquivo.writelines(novas_linhas)
            print("Bolacha editada com sucesso!")
        else:
            print("Código não encontrado.")

    elif opcao == "4":
        print("Remover bolacha do estoque")
        codigo_remover = input("Digite o código da bolacha: ")
        try:
            with open(filename, "r", encoding="utf-8") as arquivo:
                total_linhas = arquivo.readlines()
        except FileNotFoundError:
            total_linhas = []
        novas_linhas = []
        encontrado = False

        for linha in total_linhas:
            conteudo = linha.strip().split(",")
            if codigo_remover == conteudo[3]:
                encontrado = True
            else:
                novas_linhas.append(linha)
        if encontrado:
            with open(filename, "w", encoding="utf-8") as arquivo:
                arquivo.writelines(novas_linhas)
            print(f"Bolacha do código {codigo_remover} foi removida do estoque.")
        else:
            print(f"Código {codigo_remover} da bolacha não encontrado.")

    elif opcao == "5":
        print("Buscar bolacha")
        print("1. Buscar por código")
        print("2. Buscar por marca")
        tipo_busca = input("Escolha o tipo de busca (1 ou 2): ")

        if tipo_busca == "1":
            codigo_busca = input("Digite o código da bolacha: ")
            try:
                with open(filename, "r", encoding="utf-8") as arquivo:
                    total_linhas = arquivo.readlines()
            except FileNotFoundError:
                total_linhas = []
            encontrados = []
            for linha in total_linhas:
                conteudo = linha.strip().split(",")
                if len(conteudo) > 3 and codigo_busca == conteudo[3]:
                    encontrados.append(f"Produto: {conteudo[0]}, Quantidade: {conteudo[1]}, Sabor: {conteudo[2]}, Código: {conteudo[3]}")
            if encontrados:
                print("Bolacha encontrada:")
                for item in encontrados:
                    print(item)
            else:
                print("Nenhuma bolacha encontrada com esse código.")

        elif tipo_busca == "2":
            marca_busca = input("Digite a marca da bolacha: ").lower()
            try:
                with open(filename, "r", encoding="utf-8") as arquivo:
                    total_linhas = arquivo.readlines()
            except FileNotFoundError:
                total_linhas = []
            encontrados = []
            for linha in total_linhas:
                conteudo = linha.strip().split(",")
                if len(conteudo) > 0 and marca_busca == conteudo[0].lower():
                    encontrados.append(f"Produto: {conteudo[0]}, Quantidade: {conteudo[1]}, Sabor: {conteudo[2]}, Código: {conteudo[3]}")
            if encontrados:
                print("Bolachas encontradas:")
                for item in encontrados:
                    print(item)
            else:
                print("Nenhuma bolacha encontrada com essa marca.")
        else:
            print("Opção de busca inválida.")

    elif opcao == "6":
        print("Saindo do sistema. Até logo!")
        break

    else:
        print("\nOpção inválida! Digite uma opção válida.\n")