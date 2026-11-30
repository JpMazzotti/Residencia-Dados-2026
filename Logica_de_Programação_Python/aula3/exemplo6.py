hora = int(input("Digite a hora(0 a 23): "))

if hora >= 8 and hora <=12:
    print("Horário Comercial")
elif hora >=13 and hora <=14:
    print("Horário de Almoço")
else:
    print("Hora de lazer")
        