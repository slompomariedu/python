import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv('consumo_de_energia_cidades.csv')

campinas = df[df["Cidade"]== "Campinas"]
sorocaba = df[df["Cidade"]== "Sorocaba"]
ribeirao_Preto = df[df["Cidade"]== "Ribeirao_Preto"]

consumoCampinas = np.campinas["Consumo_Residencial"].sum()
consumoSorocaba = np.sorocaba["Consumo_Residencial"].sum()
consumoRibeirao = np.ribeirao_Preto["Consumo_Residencial"].sum()

plt.bar(campinas ,consumoCampinas)
plt.show()