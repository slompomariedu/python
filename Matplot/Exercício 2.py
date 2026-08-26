import pandas as pd
import matplotlib.pyplot as plt

titanic = pd.read_csv("titanic.csv", sep=',')

vivos = titanic["Survived"].sum()
mortos = (titanic["PassengerId"].count()) - vivos


plt.bar(0, vivos)
plt.bar(1, mortos)

plt.title("Quantidade de pessoas que sobreviveram ou não.")
plt.show()