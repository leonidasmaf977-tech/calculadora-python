def solicitar_numeros():
    numero1 = int(input("Digite o primeiro número: "))
    numero2 = int(input("Digite o segundo número: "))
    return numero1, numero2


def solicitar_operacao():
    while True:
        print("+---+----------------+")
        print("| 1 | Soma           |")
        print("| 2 | Subtração      |")
        print("| 3 | Multiplicação  |")
        print("| 4 | Divisão        |")
        print("+---+----------------+")
        operacao = input("Sua escolha: ")
        if operacao in ["1", "2", "3", "4"]:
            return operacao
        else:
            print("Opção inválida! Escolha 1, 2, 3 ou 4.\n")


def calcular(numero1, numero2, operacao):
    if operacao == "1":
        resultado = numero1 + numero2
        print(f"Resultado: {numero1} + {numero2} = {resultado}")
    elif operacao == "2":
        resultado = numero1 - numero2
        print(f"Resultado: {numero1} - {numero2} = {resultado}")
    elif operacao == "3":
        resultado = numero1 * numero2
        print(f"Resultado: {numero1} * {numero2} = {resultado}")
    elif operacao == "4":
        if numero2 == 0:
            print("Erro: não é possível dividir por zero!")
        else:
            resultado = numero1 / numero2
            print(f"Resultado: {numero1} / {numero2} = {resultado}")


# Chamando as funções
numero1, numero2 = solicitar_numeros()
operacao = solicitar_operacao()
calcular(numero1, numero2, operacao)