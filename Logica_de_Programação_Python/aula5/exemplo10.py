soma = 0
quantidade = 0

while True:
    numero = float(input("Digite um número: "))
    
    soma += numero
    quantidade += 1

    continuar = input("Deseja continuar? (S/s para continuar): ").strip()

    if continuar.lower() != "s":
        break

media = soma / quantidade

print("\nResultado:")
print(f"Soma dos números: {soma}")
print(f"Média dos números: {media:.2f}")

