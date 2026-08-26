import os
os.system('cls')

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt 

respiradores = pd.read_csv('respiradores.csv')

norte =["ACRE", "AMAPA", "AMAZONAS", "PARA", "RONDONIA", "RORAIMA", "TOCANTINS"]
nordeste =["ALAGOAS","BAHIA","CEARA", "MARANHÃO", "PARAIBA", "PERNAMBUCO", "PIAUI", "RIO GRANDE DO NORTE", "SERGIPE"]
centroOeste =["GOIAS", "MATO GROSSO", "MATO GROSSO DO SUL", "DISTRITO FEDERAL"]
sudeste = ["ESPIRITO SANTO", "MINAS GERAIS", "RIO DE JANEIRO", "SÃO PAULO"]
sul= ["PARANA", "RIO GRANDE DO SUL", "SANTA CATARINA"]

respiradores["Norte"] = respiradores[norte].sum(axis = 1)
respiradores["Nordeste"] = respiradores[nordeste].sum(axis = 1)
respiradores["Centro-Oeste"] = respiradores[centroOeste].sum(axis = 1)
respiradores["Sudeste"] = respiradores[sudeste].sum(axis = 1)
respiradores["Sul"] = respiradores[sul].sum(axis = 1)

plt.plot(respiradores["MES"], respiradores["Sul"],  label="Sul")
plt.plot(respiradores["MES"], respiradores["Norte"], label="Norte")
plt.plot(respiradores["MES"], respiradores["Nordeste"],  label="Nordeste")
plt.plot(respiradores["MES"], respiradores["Centro-Oeste"],  label="Centro-Oeste")
plt.plot(respiradores["MES"], respiradores["Sudeste"], label="Sudeste")


plt.title("Compra de respiradores por região")
plt.xlabel("Meses")
plt.ylabel("Quantidade de respiradores")
plt.xticks(rotation=45)
plt.grid(linestyle="dashed", color="lightgray")
plt.legend()
plt.show()

