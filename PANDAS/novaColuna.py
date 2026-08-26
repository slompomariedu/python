import pandas as pd
titanic = pd.read_csv('titanic.csv', sep=",")

def soma_sibsp_parch(linha):
    return linha["SibSp"] + linha["Parch"] 

nova_coluna = titanic.apply(soma_sibsp_parch, axis=1)


titanic["Relatives"] = nova_coluna

print(titanic)

titanic.to_csv ("titanicNovaColuna.csv", index = False)