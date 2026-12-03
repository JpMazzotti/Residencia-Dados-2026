paises = ["Brasil", "França", "Alemanha", "Irã","Chile"]

pais = input("Digite o nome do país: ")

for i in paises:
    if pais.lower() == i.lower():
        print("Este País esta na lista")
        break
else:
    print("Este País não esta na lista")
        