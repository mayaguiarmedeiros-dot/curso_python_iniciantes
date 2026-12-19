import pandas as pd
#pd.Series(["Notebook","Mouse","Teclado"])

#pd.DataFrame({
#    "Produto": ["Notebook","Mouse","Teclado"],
#    "Preço": [3500,80,150],
#    "Quantidade": [2,10,5]
#})

dados = {
    "ID": list (range(0,5)),
    "Produto": ["Notebook","Mouse","Teclado","Monitor","Mousepad"],
    "Vendedor": ["Ana","Carlos","Kamila","Maria","Joana"],
    "Quantidade": [2,10,5,3,12],
    "Preço":[3500,80,150,145,8],
    "Modelo":["Azul","Pilha","Sem fio","Curved","Emborrachado"]
}
df=pd.DataFrame(dados)
df.to_excel("dados/vendas.xlsx", index=False)