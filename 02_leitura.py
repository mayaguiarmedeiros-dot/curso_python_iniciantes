import pandas as pd

df=pd.read_excel("dados/vendas.xlsx")
# print(df.head())
# linhas,colunas=df.shape
# df.info()

print(df["Produto"])
print(df[["Produto","Preço"]])
print(df.loc[0,"Produto"])
print(df.iloc[0,1])
maior_preco=df.loc[df["Preço"]>500]

print(f"Os maiores preços são: \n {maior_preco}")
nova_venda=pd.DataFrame([{
    "ID":df["ID"].max()+1,
    "Produto": "Notebook Gamer",
    "Vendedor": "Ana",
    "Quantidade":5,
    "Preço": 2500,
}])
nova_venda["Total"]=nova_venda["Preço"]*nova_venda["Quantidade"]

print(nova_venda)

editado=df.copy()
editado["Status"]="Concluído"
editado["Total"]=editado["Quantidade"]*editado["Preço"]
editado.loc[0,"Preço"]=3800
editado.loc[editado["Produto"]=="Mouse","Preço"]=100
df=pd.concat([editado,nova_venda],ignore_index=True)
df.to_excel("dados/nova_venda.xlsx", index=False)
