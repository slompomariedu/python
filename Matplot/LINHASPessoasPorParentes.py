import pandas as pd
import matplotlib.pyplot as plt
import numpy as np


titanic = pd.read_csv("titanic.csv", sep = ",")

titanic["Total parentes"] = titanic["Parch"] + titanic["SibSp"]

total_parentes = titanic["Total parentes"].value_counts().sort_index()   #value_counts > CONTA QUANTAS VEZES CADA VALOR APARECE    #sort_index() -> ORGANIZA OS VALORES PELO INDICE
pais = titanic["Parch"].value_counts().sort_index()
irmaos = titanic["SibSp"].value_counts().sort_index()
plt.plot(total_parentes.index,total_parentes.values, color = 'blue',  marker = 'o', linewidth = 2)#grafico de linhas
plt.plot(pais.index, pais.values, color = 'green', marker = '>', linewidth = 2)
plt.plot(irmaos.index, irmaos.values, color = 'orange', marker = 'x', linewidth = 2)
plt.grid(zorder = 0)
plt.title("Quantidade de pessoas por idade")


plt.show()#mostra o grafico na tela