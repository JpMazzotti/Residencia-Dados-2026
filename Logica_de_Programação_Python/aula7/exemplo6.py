notas = []

for i in range(4):
    nota = float(input(f"Digite a {i+1}ª nota: "))
    notas.append(nota)

soma = 0

for nota in notas:
    soma += nota

media = soma / 4

print("Notas:", notas)
print("Média:", media)