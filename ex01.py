print("\nOpções")
print("1 - Par ou ímpar")
print("2 - Verifique o número")
print("\n3 - DObro")
continuar = "s"
while continuar == "s":

    op = int(input("Escolha uma opção: "))
    match op:
        case 1:
            print(" 1 - Par ou ímpar")
            numero = int(input("Escolha um número: "))
            if numero %2 == 0:
                print("o número é par.")
            else:
                print("o número é ímpar.")
        case 2:
            print(" 2 - Verifique o número")
            numero1 = int(input("Escolha o 1º número: "))
            numero2 = int(input("Escolha o 2º número: "))
            if numero1 > numero2:
                print(f"{numero1} é maior.")
            elif numero1 < numero2:
                print(f"{numero2} é maior.")
            else:
                print("Os números são iguais.")
        case 3:
            print(" 3 - Dobro")
            n  = int(input("Escolha o 1º número: "))
            print(f"O dobro do número é: {n*2}")
        case _:
            print("Opção inválida")

    continuar = input("Deseja continuar? (s/n)").lower().strip() #strip serve para excluir os espaços
    if continuar != "s":
        print("Programa encerrado")
        break #interromper a linha de comando do case