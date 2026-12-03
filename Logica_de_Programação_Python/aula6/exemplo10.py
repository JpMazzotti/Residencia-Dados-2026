lista = [10,40,20,30]
soma = 0
maior = 0
for i in lista:
    soma = soma + i
    if i > maior:
        maior = i
print(f"soma da lista: {soma}")
print(maior)