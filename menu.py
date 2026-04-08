def exercicio1():
    nome = input("Digite seu nome: ")
    print(f"Olá, {nome}! Seja bem-vindo!")
def exercicio2():
    n1 = float(input("Digite o primeiro número: "))
    n2 = float(input("Digite o segundo número: "))
    print("Soma:", n1 + n2)
    print("Subtração:", n1 - n2)
    print("Multiplicação:", n1 * n2)
    print("Divisão:", n1 / n2)
def exercicio3():
    idade = int(input("Digite sua idade: "))
    if idade < 18:
        print("Menor de idade")
    elif idade <= 59:
        print("Adulto")
    else:
        print("Idoso")
def exercicio4():
    num = int(input("Digite um número para ver a tabuada: "))
    for i in range(1, 11):
        print(f"{num} x {i} = {num * i}")
def exercicio5():
    numeros = []
    for i in range(5):
        numeros.append(float(input(f"Digite o {i+1}º número: ")))
    print("Maior:", max(numeros))
    print("Menor:", min(numeros))
    print("Média:", sum(numeros) / len(numeros))
def exercicio6():
    senha_correta = "1234"
    tentativas = 3
    while tentativas > 0:
        senha = input("Digite a senha: ")
        if senha == senha_correta:
            print("Acesso liberado")
            return
        else:
            tentativas -= 1
            print(f"Senha incorreta. Tentativas restantes: {tentativas}")
    print("Conta bloqueada")
def exercicio7():
    for i in range(1, 101):
        if i % 3 == 0 and i % 5 == 0:
            print("FizzBuzz")
        elif i % 3 == 0:
            print("Fizz")
        elif i % 5 == 0:
            print("Buzz")
        else:
            print(i)
def exercicio8():
    def eh_primo(n):
        if n < 2:
            return False
        for i in range(2, int(n**0.5) + 1):
            if n % i == 0:
                return False
        return True
    numero = int(input("Digite um número para verificar se é primo: "))
    print("É primo?", eh_primo(numero))
def exercicio9():
    texto = input("Digite uma palavra: ")
    print("Invertida:", texto[::-1])
def exercicio10():
    texto = input("Digite uma palavra: ")
    contagem = {}
    for letra in texto:
        if letra in contagem:
            contagem[letra] += 1
        else:
            contagem[letra] = 1
    print(contagem)
def exercicio11():
    lista = [1, 2, 2, 3, 4, 4, 5]
    sem_duplicados = list(set(lista))
    print(sem_duplicados)
def exercicio12():
    def maior_subarray(arr):
        max_atual = max_global = arr[0]
        for num in arr[1:]:
            max_atual = max(num, max_atual + num)
            max_global = max(max_global, max_atual)
        return max_global
    array = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
    print("Maior soma de subarray:", maior_subarray(array))
while True:
    print("\n===== MENU =====")
    print("1 - Saudação")
    print("2 - Operações matemáticas")
    print("3 - Classificação de idade")
    print("4 - Tabuada")
    print("5 - Lista de números")
    print("6 - Login")
    print("7 - FizzBuzz")
    print("8 - Número primo")
    print("9 - Inverter string")
    print("10 - Contar caracteres")
    print("11 - Remover duplicados")
    print("12 - Maior subarray")
    print("0 - Sair")
    opcao = input("Escolha uma opção: ")
    if opcao == "1":
        exercicio1()
    elif opcao == "2":
        exercicio2()
    elif opcao == "3":
        exercicio3()
    elif opcao == "4":
        exercicio4()
    elif opcao == "5":
        exercicio5()
    elif opcao == "6":
        exercicio6()
    elif opcao == "7":
        exercicio7()
    elif opcao == "8":
        exercicio8()
    elif opcao == "9":
        exercicio9()
    elif opcao == "10":
        exercicio10()
    elif opcao == "11":
        exercicio11()
    elif opcao == "12":
        exercicio12()
    elif opcao == "0":
        print("Saindo...")
        break
    else:
        print("Opção inválida!")