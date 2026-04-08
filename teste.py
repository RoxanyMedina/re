while True:
    print("\nMENU")
    print("1 - Dizer Olá")
    print("2 - Somar números")
    print("0 - Sair")

    opcao = input("Escolha: ")

    if opcao == "1":
        print("Olá!")

    elif opcao == "2":
        n1 = int(input("Número 1: "))
        n2 = int(input("Número 2: "))
        print("Soma:", n1 + n2)

    elif opcao == "0":
        print("Saindo...")
        break

    else:
        print("Opção inválida")