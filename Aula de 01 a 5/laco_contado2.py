inicio=int(input("Digite um número inicial:"))
fim=int(input("Digite um número final:"))

if inicio < fim:
    for i in range (inicio, fim, 5):
        print(i)
else:
    for i in range (inicio, fim, -5):
            print(i)

