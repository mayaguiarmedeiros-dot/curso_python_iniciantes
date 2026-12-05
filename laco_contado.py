#vamos fazer um for onde o usuario vai dizer o numero inicial e o final, o passo será sempre 4
inicio=int (input ("Digite o número inicial:"))
fim=int(input("Digite o número final:"))

if inicio < fim:
    for i in range (inicio, fim, 4):
        print(i)
else:
    for i in range (inicio, fim, -4):
            print(i)