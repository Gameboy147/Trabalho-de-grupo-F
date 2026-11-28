import os
import json

file = "lista_clientes.json"
dados_clientes = []

def guardar_clientes():
    with open(file, "w", encoding="utf-8") as ficheiro:
        json.dump(dados_clientes, ficheiro, ensure_ascii=False)
        ficheiro.write("\n")

def carregar_clientes():
    global dados_clientes

    if os.path.exists(file):
        with open(file, "r", encoding="utf-8") as ficheiro:
            dados_clientes = json.load(ficheiro)
    else:
        dados_clientes = []

def mostrar_clientes(filtro=None):
    global dados_clientes
    print("\n\n--- LISTA DE CLIENTES ---")

    if filtro is not None:
        dados_clientes = [cliente for cliente in dados_clientes if filtro in cliente[0] or filtro in cliente[1]]

    for i in range(len(dados_clientes)):
        print("\nCliente", i + 1)
        print("Nome:", dados_clientes[i][0])
        print("nº ID civil:", dados_clientes[i][1])
        print("Telemóvel:", dados_clientes[i][2])
        print("Email:", dados_clientes[i][3])

    if os.path.exists(file):
        with open(file, "r", encoding="utf-8") as ficheiro:
            dados_clientes = json.load(ficheiro)


def inserir_cliente():
    print("\n--- CRIAR CLIENTE ---")

    nome = input("Nome do cliente: ")
    id_civil = input("Número do ID civil do cliente: ")
    email = input("Email do cliente: ")
    tele = input("Número de telemóvel do cliente: ")

    cliente = [nome, id_civil, email, tele]

    dados_clientes.append(cliente)

    guardar_clientes()

    print("\nCliente inserido com sucesso!")

def ver_clientes():
    opcao = input("\nQuais clientes quer ver? \n" \
        "1. Todos\n" \
        "2. Por nome\n" \
        "3. Por ID civil\n")
    
    if opcao == "1":
        mostrar_clientes()
    elif opcao == "2":
        nome = input("\nInsira o nome do cliente que quer ver: ")
        mostrar_clientes(nome)
    elif opcao == "3":
        id_civil = input("\nInsira o número do ID civil do cliente que quer ver: ")
        mostrar_clientes(id_civil)
    else:
        print("Opção inválida!")

def editar_cliente():
    numero = int(input("\nQual o número do cliente que quer editar? "))

    if numero < 1 or numero > len(dados_clientes):
        print("Número inválido!")
        return

    cliente = dados_clientes[numero - 1]

    print("\n--- EDITAR CLIENTE ---")
    print("Deixe em branco aquilo que não pretende alterar.")

    nome = input("Novo nome (" + cliente[0] + "): ")
    if nome != "":
        cliente[0] = nome

    id_civil = input("Novo ID civil (" + cliente[1] + "): ")
    if id_civil != "":
        cliente[1] = id_civil

    email = input("Novo email (" + cliente[2] + "): ")
    if email != "":
        cliente[2] = email

    tele = input("Novo telemóvel (" + cliente[3] + "): ")
    if tele != "":
        cliente[3] = tele

    guardar_clientes()

    print("\nCliente editado com sucesso!")


def remover_cliente():
    numero = int(input("\nQual o número do cliente que quer eliminar? "))

    if numero < 1 or numero > len(dados_clientes):
        print("Número inválido!")
        return

    confirmacao = input("Tem a certeza que quer eliminar este cliente? (s/n): ")

    if confirmacao.lower() == "s":
        dados_clientes.pop(numero - 1)

        guardar_clientes()

        print("Cliente eliminado com sucesso!")
    else:
        print("Operação cancelada.")



carregar_clientes()

while True:
    op = int(input("\n\nO que quer fazer? \n" \
    "1 - Inserir cliente\n" \
    "2 - Ver clientes\n" \
    "3 - Editar cliente\n" \
    "4 - Remover cliente\n" \
    "5 - Sair\n"))
    match op:
        case 1:
            inserir_cliente()
        case 2:
            ver_clientes()
        case 3:
            editar_cliente()
        case 4:
            remover_cliente()
        case 5:
            print("\nA sair...")
            break
