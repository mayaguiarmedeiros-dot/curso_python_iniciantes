ano_atual = 2026

nome=input("Digite o seu nome: ")
ano_nascimento = int (input (f"Olá, {nome}, digite o ano que você nasceu: "))
#print (type(ano_nascimento))
idade=ano_atual-ano_nascimento
maior_idade=True if idade>=18 else False
print(f"Olá, {nome}, você tem {idade} anos de vida!!")

if idade >=18:
    print("Você é maior de idade.")
else:
    print("Você é menor de idade.")

can_vote=True if idade>=16 else False
can_drive=True if maior_idade else False

print(f"Você { "" if can_drive else "não"} pode dirigir" )
print(f"Você { "" if can_vote else "não"}pode votar" )

