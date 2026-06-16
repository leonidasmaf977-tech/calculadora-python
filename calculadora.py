import math
def solicitar_numeros():
    numeros = []
    while True:
        entrada = input("Digite um número (ou 'fim' para calcular): ")
        if entrada == "fim":
            return numeros
        else:
            try:
                numeros.append(int(entrada))
            except ValueError:
                print("Entrada inválida. Por favor, digite um número ou 'fim' para calcular.\n")



def solicitar_operacao():
    while True:
        print("+---+----------------+")
        print("| 1 | Soma           |")
        print("| 2 | Subtração      |")
        print("| 3 | Multiplicação  |")
        print("| 4 | Divisão        |")
        print("| 5 | Potenciação    |")
        print("| 6 | Radiciação     |")
        print("| 7 | Logarítmo       |")
        print("| 8 | Fatorial        |")
        print("+---+----------------+")
        operacao = input("Sua escolha: ")
        if operacao in ["1", "2", "3", "4","5","6","7","8"]:
            return operacao
        else:
            print("Opção inválida! Escolha 1, 2, 3,4, 5, 6,7 ou 8.\n")


def calcular(numeros, operacao):
    if operacao == "1":
        print(f"\nSomando: {numeros}")

        resultado = sum(numeros)
    elif operacao == "2":
        print(f"\nSubtraindo: {numeros}")
        resultado = numeros[0]
        for n in numeros[1:]:
            resultado -= n
    elif operacao == "3":
        print(f"\nMultiplicando: {numeros}")
        resultado = numeros[0]
        for n in numeros[1:]:
            resultado *= n
    elif operacao == "4":
        print(f"\nDividindo: {numeros}")
        if 0 in numeros[1:]:
            print("Erro: não é possível dividir por zero!")
            return
        else:
            resultado = numeros[0]
            for n in numeros[1:]:
                resultado /= n
    elif operacao == "5":
        print(f"\nPotenciando: {numeros}")
        resultado = numeros[0]
        for n in numeros[1:]:
            resultado **= n
    elif operacao == "6":
        print(f"\nRadiciando: {numeros}")
        resultado = math.sqrt(numeros[0])
    elif operacao == "7":
        print(f"\nLogaritimando: {numeros}")
        resultado = math.log10(numeros[0])
    elif operacao == "8":
        print(f"\nFatorializando: {numeros}")
        resultado = math.factorial(numeros[0])  
    print(f"Resultado: {resultado}")

while True:
    numeros = solicitar_numeros()
    operacao = solicitar_operacao()
    calcular(numeros, operacao)
    repetir = input("\nDeseja realizar outra operação? (s/n): ")
    if  repetir== "n":
        print("Encerrando a calculadora. Até mais!")
        break
