import os
import json
from datetime import date

file = "lista_reservas.json"
dados_reservas = []

def guardar_reservas():
    """
    Guarda a lista de reservas num ficheiro JSON.

    Escreve os dados das reservas no ficheiro definido pela variável
    'file', utilizando a codificação UTF-8 e preservando os caracteres
    especiais.
    """
    with open(file, "w", encoding="utf-8") as ficheiro:
        json.dump(dados_reservas, ficheiro, ensure_ascii=False)
        ficheiro.write("\n")

def carregar_reservas():
    """
    Carrega os dados das reservas a partir do ficheiro JSON.

    Se o ficheiro existir, lê os dados e atualiza a lista global
    'dados_reservas'. Caso contrário, inicializa a lista vazia.

    Returns:
        None
    """
    global dados_reservas

    if os.path.exists(file):
        with open(file, "r", encoding="utf-8") as ficheiro:
            dados_reservas = json.load(ficheiro)
    else:
        dados_reservas = []

def mostrar_reservas(ordem):
    """
    Apresenta a lista de reservas ordenada segundo um critério escolhido.

    Permite ordenar as reservas por data, nome do cliente ou quarto.
    Para cada reserva, apresenta o nome, datas de check-in e check-out,
    duração da estadia, hora de chegada, tipo de quarto, número do quarto,
    preço e pedidos especiais.

    Args:
        ordem (str): Critério de ordenação das reservas. Pode ser
        'data', 'nome' ou 'quarto'.

    Returns:
        None
    """
    print("\n\n--- LISTA DE RESERVAS POR " + ordem.upper() + " ---")

    if ordem == "data":
        dados_reservas.sort(key=lambda x: x[3])
    elif ordem == "nome":
        dados_reservas.sort(key=lambda x: x[0])
    elif ordem == "quarto":
        dados_reservas.sort(key=lambda x: x[8])

    for i in range(len(dados_reservas)):
        print("\nReserva", i + 1)
        print("Nome:", dados_reservas[i][0])
        print("Check-in:", dados_reservas[i][1])
        print("Check-out:", dados_reservas[i][2])
        print("Duração:", dados_reservas[i][3], "dias")
        print("Hora de chegada:", dados_reservas[i][4])
        print("Tipo de quarto:", dados_reservas[i][5])
        print("Quarto:", dados_reservas[i][6])
        print("Preço:", dados_reservas[i][7], "€")
        print("Pedidos:", dados_reservas[i][8])

def inserir_reserva():
    """
    Solicita os dados de uma nova reserva e adiciona-a à lista.

    Recolhe o nome do cliente, datas de check-in e check-out,
    hora de chegada, tipo de quarto, número do quarto, preço
    e eventuais pedidos especiais.

    Calcula automaticamente a duração da estadia, em dias,
    e guarda a nova reserva no ficheiro JSON.

    Returns:
        None
    """
    print("\n--- CRIAR RESERVA ---")

    nome = input("Nome de quem fez a reserva: ")
    check_in = input("Dia de chegada da reserva (dd/mm/yyyy): ")
    check_out = input("Dia de saída da reserva (dd/mm/yyyy): ")
    hora_chegada = input("Hora de chegada da reserva: ")
    tipo_quarto = input("Tipo de quarto da reserva: ")
    quarto = input("Quarto da reserva: ")
    preco = float(input("Preço da reserva: "))
    pedidos = input("Quaisquer pedidos de quem fez a reserva: ")

    dia_check_in = check_in.split("/")
    dia_check_out = check_out.split("/")
    dia_check_in = date(int(dia_check_in[2]), int(dia_check_in[1]), int(dia_check_in[0]))
    dia_check_out = date(int(dia_check_out[2]), int(dia_check_out[1]), int(dia_check_out[0]))
    dia_diferenca = (dia_check_out - dia_check_in).days

    reserva = [nome, check_in, check_out, 
                      dia_diferenca, hora_chegada, tipo_quarto,
                      quarto, preco, pedidos]

    dados_reservas.append(reserva)

    guardar_reservas()

    print("\nReserva inserida com sucesso!")

def ver_reservas():
    """
    Permite consultar as reservas segundo diferentes critérios.

    Apresenta um menu que permite escolher entre visualizar
    as reservas ordenadas por data, nome do cliente ou quarto.

    Returns:
        None
    """
    opcao = input("\nPor qual ordem quer ver as reservas? \n" \
        "1. Por data\n" \
        "2. Por nome\n" \
        "3. Por quarto\n")
    
    if opcao == "1":
        mostrar_reservas("data")
    elif opcao == "2":
        mostrar_reservas("nome")
    elif opcao == "3":
        mostrar_reservas("quarto")
    else:
        print("Opção inválida!")

def editar_reserva():
    """
    Permite editar os dados de uma reserva existente.

    Solicita o número da reserva a editar e permite alterar
    o nome do cliente, datas de check-in e check-out, hora
    de chegada, tipo de quarto, número do quarto, preço
    e pedidos especiais.

    Recalcula automaticamente a duração da estadia após
    a alteração das datas.

    Os campos deixados em branco mantêm os valores anteriores.

    Returns:
        None
    """
    numero = int(input("\nQual o número da reserva que quer editar? "))

    if numero < 1 or numero > len(dados_reservas):
        print("Número inválido!")
        return

    reserva = dados_reservas[numero - 1]

    print("\n--- EDITAR RESERVA ---")
    print("Deixe em branco aquilo que não pretende alterar.")

    nome = input("Novo nome (" + reserva[0] + "): ")
    if nome != "":
        reserva[0] = nome

    check_in = input("Novo check-in (" + reserva[1] + "): ")
    if check_in != "":
        reserva[1] = check_in

    check_out = input("Novo check-out (" + reserva[2] + "): ")
    if check_out != "":
        reserva[2] = check_out

    dia_check_in = check_in.split("/")
    dia_check_out = check_out.split("/")
    dia_check_in = date(int(dia_check_in[2]), int(dia_check_in[1]), int(dia_check_in[0]))
    dia_check_out = date(int(dia_check_out[2]), int(dia_check_out[1]), int(dia_check_out[0]))
    dia_diferenca = (dia_check_out - dia_check_in).days
    reserva[3] = dia_diferenca

    hora_chegada = input("Nova hora de chegada (" + reserva[4] + "): ")
    if hora_chegada != "":
        reserva[4] = hora_chegada

    tipo_quarto = input("Novo tipo de quarto (" + reserva[5] + "): ")
    if tipo_quarto != "":
        reserva[5] = tipo_quarto

    quarto = input("Novo quarto (" + reserva[6] + "): ")
    if quarto != "":
        reserva[6] = quarto

    preco = input("Novo preço (" + str(reserva[7]) + "): ")
    if preco != "":
        reserva[7] = float(preco)

    pedidos = input("Novos pedidos (" + reserva[8] + "): ")
    if pedidos != "":
        reserva[8] = pedidos

    guardar_reservas()

    print("\nReserva editada com sucesso!")


def remover_reserva():
    """
    Remove uma reserva da lista após confirmação do utilizador.

    Solicita o número da reserva a eliminar e pede uma confirmação.
    Caso o utilizador confirme, remove a reserva da lista e atualiza
    o ficheiro JSON.

    Se o utilizador não confirmar, a operação é cancelada.

    Returns:
        None
    """
    numero = int(input("\nQual o número da reserva que quer eliminar? "))

    if numero < 1 or numero > len(dados_reservas):
        print("Número inválido!")
        return

    confirmacao = input("Tem a certeza que quer eliminar esta reserva? (s/n): ")

    if confirmacao.lower() == "s":
        dados_reservas.pop(numero - 1)

        guardar_reservas()

        print("Reserva eliminada com sucesso!")
    else:
        print("Operação cancelada.")



carregar_reservas()

def menu_reservas():
    while True:
        op = int(input("\n\nO que quer fazer? \n" \
        "1 - Inserir reserva\n" \
        "2 - Ver reservas\n" \
        "3 - Editar reserva\n" \
        "4 - Remover reserva\n" \
        "5 - Sair\n"))
        match op:
            case 1:
                inserir_reserva()
            case 2:
                ver_reservas()
            case 3:
                editar_reserva()
            case 4:
                remover_reserva()
            case 5:
                print("\nA sair...")
                break
