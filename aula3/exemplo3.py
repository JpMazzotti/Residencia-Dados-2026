nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))
media = (nota1+nota2)/2

if media >=9:
    print("Aprovado com mérito")
elif media >=6:
    print("Aprovado")    
elif media >=5:
    print("Recuperação")
else:
    print("Reprovado")
            