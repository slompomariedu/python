import os
os.system('cls')

import pandas as pd
import matplotlib.pyplot as plt

titanic = pd.read_csv("titanic.csv", sep=',')

vivos = titanic["Survived"].sum()
mortos = (titanic["PassengerId"].count()) - vivos

plt.bar("Survived", vivos, edgecolor = "black", color = "pink")
plt.bar("Not Survived", mortos, edgecolor = "black", color = "pink")

plt.xticks(rotation = "vertical")
plt.title("Quantidade de pessoas que sobreviveram ou não.")
plt.show()