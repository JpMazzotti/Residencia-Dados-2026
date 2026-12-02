palavra = input("Digite uma palavra: ")


quantidade_vogais = 0

for letra in palavra:
    if letra in "aeiou":
        quantidade_vogais += 1

print(f"A palavra possui {quantidade_vogais} vogal(is).")