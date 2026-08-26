import pandas as pd
titanic = pd.read_csv('titanicFaixaEtaria.csv', sep=",")

titanic = titanic.fillna(round(titanic["Age"].mean()))

titanic = titanic[titanic["Survived"] == 1]
titanic = (titanic[titanic["Sex"] == "female"] | titanic[titanic["FaixaEtaria"] == "Criancas"] ).count

#titanic = titanic[titanic["Sex"] == "female"]
print(titanic)