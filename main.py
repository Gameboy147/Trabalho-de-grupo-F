import quartos
import clientes
import reservas
import Funcionarios

while True:
    print("\n========== MENU PRINCIPAL ==========")
    print("1 - Gestão de Quartos")
    print("2 - Gestão de Clientes")
    print("3 - Gestão de Reservas")
    print("4 - Gestão de Funcionários")
    print("5 - Sair")
    print("====================================")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        quartos.menu_quartos()
    elif opcao == "2":
        clientes.menu_clientes()
    elif opcao == "3":
        reservas.menu_reservas()
    elif opcao == "4":
        Funcionarios.menu_funcionarios()
    elif opcao == "5":
        print("A sair da aplicação...")
        break
    else:
        print("Opção inválida! Tente novamente.")