idade = int(input("Digite uma idade: "))
nome = input("Digite um nome: ")
if idade >=10 and idade <=17:
    print("Categoria de base")
elif idade >=18 and idade <=40:
    print("Profissional")
elif idade >40:
    print("Master")
elif idade >=1 and idade <10:
    print("Escolinha")
else:
    print("Categoria inválida")
    
                   