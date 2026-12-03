cidades = ["Rio de Janeiro", "São Paulo", "Minas", "Espirito Santo"]

procurar = input("Digite uma cidade: ")

for i in cidades:
    if procurar.lower() == i.lower():
        print("Esta cidade esta na lista")
        break
else:
    print("Cidade nao encontrada")