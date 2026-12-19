def saudar_aniversario (nome, nascimento):
    ano_atual = 2026
    idade =ano_atual-nascimento
    print(f"Feliz aniversário,{nome}, você tem {idade} anos de vida!")

def calcular_media (n1,n2,n3,n4,n5)-> float:
    media=(n1+n2+n3+n4+n5)/5

    return media

def contar_vogais(texto):
    vogais = "aeiouAEIOUÃÁÂãáâéÉêíÍÚ"
    contador=0
    for letra in texto:
        if letra in vogais:
            contador+=1
    return contador





def verificar_par(numero):
    numero%2==0
    if numero==0:
        print(input(f"Digite o numero:{numero}"))