nome = (input("Digite um nome: "))
idade = int(input("Digite uma idade: "))
condicao_especial = (input("Digite a condição especial (deficiente, gestante , ou nenhuma): "))

if idade > 65 or condicao_especial == "deficiente" or condicao_especial == "gestante" :
    print("Fila preferencial")
else:
    print("Fila comum")  





