meses = [
    "Janeiro", "Fevereiro", "Março", "Abril",
    "Maio", "Junho", "Julho", "Agosto",
    "Setembro", "Outubro", "Novembro", "Dezembro"
]

temperaturas = []

for mes in meses:
    temp = float(input(f"Digite a temperatura média de {mes}: "))
    temperaturas.append(temp)

media_anual = sum(temperaturas) / len(temperaturas)

print(f"\nMédia anual: {media_anual:.2f}°C")

print("\nTemperaturas acima da média anual:")
for i in range(len(temperaturas)):
    if temperaturas[i] > media_anual:
        print(f"{meses[i]}: {temperaturas[i]}°C")