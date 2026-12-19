empresas=[
    {
        "Empresa": "Salmo 91",
        "CNPJ": "00.000.000/0001-00",
        "Endereço": "Av. Brasil, Manaus"
    },
    {
        "Empresa": "Tropical Multiloja",
        "CNPJ": "00.000.000/0002-00",
        "Endereço": "V8, Manaus"   
    },
    {
        "Empresa": "Havan",
        "CNPJ": "00.000.000/0003-00",
        "Endereço": "Av. das Torres, Manaus"   
    }
]

print(empresas[1] ["Empresa"], empresas[1]["CNPJ"], empresas[1]["Endereço"])
print(empresas[0] ["Empresa"], empresas[0]["CNPJ"], empresas[0]["Endereço"])

for i in (empresas):
    print (i)