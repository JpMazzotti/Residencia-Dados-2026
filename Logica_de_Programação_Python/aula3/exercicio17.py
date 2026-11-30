peso = float(input("Digite o seu peso: "))
altura = float(input("Digite a sua altura em centimetros: "))

imc = peso/(altura**2)

if imc <18.5:
    print("Abaixo do peso normal")
elif imc >=18.5 and imc <=24.9:
    print("Peso normal")
elif imc >=25 and imc <=29.9:
    print("Excesso de peso")
elif imc >=30 and imc <=34.9:
    print("Obesidade")
else:
    print("Calculo inválido")
                    