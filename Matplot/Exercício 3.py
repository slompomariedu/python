import pandas as pd
import matplotlib.pyplot as plt

titanic = pd.read_csv("titanic.csv", sep=",")

def relatives(linha):
    return linha["SibSp"] + linha["Parch"]

titanic["Relatives"] = titanic.apply(relatives, axis=1)

x = [i for i in range(11)]
TotalParentes = [int(titanic[titanic["Relatives"] == i]["PassengerId"].count()) for i in x]
NumIrmao = [int(titanic[titanic["SibSp"] == i]["PassengerId"].count()) for i in x]
NumPais = [int(titanic[titanic["Parch"] == i]["PassengerId"].count()) for i in x]

plt.figure(layout="tight")
plt.plot(x, TotalParentes, color="blue", marker="o", label="Total de parentes")
plt.plot(x, NumIrmao, color="orange", marker="x", label="Número de irmão/conjuges a bordo")
plt.plot(x, NumPais, color="green", marker="v", label="Número de filhos/pais a bordo")
plt.title("Quantidade de pessoas por quantidade de parentes à bordo", fontweight="bold")
plt.grid()

plt.xticks(x)
plt.legend()
plt.show()