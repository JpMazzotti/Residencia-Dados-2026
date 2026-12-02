quantidade = int(input("Quantas pessoas serão cadastradas? "))

maiores = 0
menores = 0


for i in range(quantidade):
    idade = int(input(f"Digite a idade da pessoa {i + 1}: "))

    if idade >= 18:
        maiores += 1
    else:
        menores += 1

print("\nResultado:")
print(f"Maiores de idade: {maiores}")
print(f"Menores de idade: {menores}")