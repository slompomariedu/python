import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

titanic = pd.read_csv("matplot/titanic.csv", sep = ",")

homens = titanic[titanic["Sex"] == 'male']
mulheres = titanic[titanic["Sex"] == 'female']
idade_homem = homens["Age"].value_counts().sort_index()
idade_mulheres = mulheres["Age"].value_counts().sort_index()

plt.scatter(idade_homem.index,idade_homem.values, color = 'orange')
plt.scatter(idade_mulheres.index,idade_mulheres.values, color = 'pink')
plt.xticks(rotation = 90)
plt.yticks(np.arange(2.5, 18, 2.5), rotation = 0)
plt.title("Quantidade de pessoas por idade")
plt.xlabel("Idade")
plt.ylabel("Quantidade de pessoas", rotation = 90)
plt.show()