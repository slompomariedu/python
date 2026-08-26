import os
os.system('cls')

import pandas as pd

imoveis = pd.read_csv("dados.csv", sep=',',encoding='latin1')

imoveis = imoveis[imoveis["quartos"] == 3]
imoveis = imoveis[imoveis["bairro"] == "Tijuca"]
imoveis = imoveis[imoveis["area"] > 130]
imoveis = imoveis.sort_values(by="preco").head(1)

print(imoveis)

