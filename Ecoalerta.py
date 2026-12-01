# EcoAlerta Global Solutions - FIAP


# Listas para guardar os dados dos usuários
lista_nomes = []
lista_regioes = []
lista_telefones = []
lista_ocorrencias = []

# Zonas
lista_zonas = ["Centro", "ZN", "ZS", "ZL", "ZO"]
# Situação de cada zona (exemplo)
lista_situacoes = ["Normal", "Atenção", "Normal", "Alerta", "Normal"]

# Regiões aceitas no cadastro
regioes_validas = ["centro", "zona norte", "zona sul", "zona leste", "zona oeste"]


def cadastrar_usuario():
    print("\n--- Cadastro ---")

    # Nome completo
    while True:
        nome = input("Nome completo: ").strip()
        if nome.replace(" ", "").isalpha() and len(nome.split()) >= 2:
            break
        print("Erro: digite o nome completo, somente com letras.")

    # Região
    while True:
        regiao = input("Região em que habita (centro, zona norte, zona sul, zona leste, zona oeste): ").strip().lower()
        if regiao in regioes_validas:
            break
        print("Erro: região inválida. Escolha uma das opções indicadas.")

    # Telefone
    while True:
        telefone = input("Número de telefone (9 dígitos): ").strip()
        if telefone.isdigit() and len(telefone) == 9:
            break
        print("Erro: o telefone deve ter exatamente 9 números.")

    # Salva as respostas nas listas
    lista_nomes.append(nome)
    lista_regioes.append(regiao)
    lista_telefones.append(telefone)
    print("Cadastro realizado com sucesso!")


def consultar_zonas():
    print("\n--- Situação das zonas ---")

    # Mostra as zonas numeradas
    for indice in range(len(lista_zonas)):
        print(f"{indice + 1} - {lista_zonas[indice]}")

    # Pede o número da zona
    while True:
        opcao_zona = input("Digite o número da zona (1 a 5): ").strip()
        if opcao_zona.isdigit() and 1 <= int(opcao_zona) <= 5:
            break
        print("Erro: digite um número de 1 a 5.")

    posicao = int(opcao_zona) - 1
    print(f"Situação da zona {lista_zonas[posicao]}: {lista_situacoes[posicao]}")


def relatar_ocorrencia():
    print("\n--- Relatar ocorrência ---")

    while True:
        descricao = input("Descreva a ocorrência: ").strip()
        if descricao != "":
            break
        print("Erro: escreva alguma coisa para registrar a ocorrência.")

    lista_ocorrencias.append(descricao)
    print("Ocorrência registrada. Obrigado por ajudar!")


def main():
    print("=== Bem-vindo ao menu do EcoAlerta ===")

    while True:
        print("\nDigite 1 para se cadastrar")
        print("Digite 2 para situação das zonas")
        print("Digite 3 para relatar uma ocorrência")
        print("Digite 4 para sair")
        opcao_menu = input("Escolha uma opção: ").strip()

        match opcao_menu:
            case "1":
                cadastrar_usuario()
            case "2":
                consultar_zonas()
            case "3":
                relatar_ocorrencia()
            case "4":
                print("Obrigado por utilizar o EcoAlerta")
                break
            case _:
                print("Opção inválida. Digite um número de 1 a 4.")


main()