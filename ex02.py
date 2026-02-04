"""
Escreva um algoritmo em Python que leia e escreva na tela a entrada de um nome e duas 
provas. Calcule sua média. Mostre ao usuário se ele está aprovado ou reprovado com 
parâmetro de média maior ou igual a 6.0. Implemente a estrutura while para mostrar ao 
usuário que ele só pode usar os valores das provas entre 0.0 e 10.0"
"""

nome = input("Nome: ")
while True:                        #significa enquanto for verdadeiro
    p1 = float(input("Prova 01: (0,0 e 10,0) ").replace(",","."))
    if p1 >=0.0 and p1 <= 10.0:
        break
    else:
        print("Nota inválida. Digite um valor entre 0,0 e 10,0")

while True:   
    p2 = float(input("Prova 02: (0,0 e 10,0) ").replace(",","."))
    if p2 >=0.0 and p2 <= 10.0:
        break
    else:
        print("Nota inválida. Digite um valor entre 0,0 e 10,0")

md = (p1+p2)/2


if md >= 6:
    resultado = "Aprovado"
elif md >= 5:
    resultado = "Recuperação"
else:
    resultado = "Reprovado"

print(f"\nNome: {nome}")
print(f"Prova 01: {p1}")
print(f"Prova 02: {p2}")
print(f"Média: {md:.1f}")
print(f"Resultado: {resultado}")