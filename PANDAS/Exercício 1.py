
import os
os.system('cls')

import pandas as pd

titanic = pd.read_csv("titanic.csv", sep=',')

relatório = titanic.groupby("Sex").agg(MédiaIdade=("Age", 'mean'))

relatório["Vivos"] = titanic[titanic["Survived"] == 1].groupby("Sex")["PassengerId"].count()
relatório["Mortos"] = titanic[titanic["Survived"] == 0].groupby("Sex")["PassengerId"].count()
print(relatório)