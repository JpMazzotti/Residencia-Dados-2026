entrada = int(input("Digite a quantidade de pessoas cadastradas: "))

maiores = 0
menores = 0

for i in range(entrada):
    idade = int(input(f"Digite a idade da pessoa : "))
    
    if idade >=18:
        maiores +=1
    else:
        menores +=1
print("Maior", maiores)
print("Menor", menores)
    
    