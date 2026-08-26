import os
os.system('cls')

import pandas as pd


#Leia o arquivo train.csv usando Pandas e guarde a tabela na variável train
train = pd.read_csv("train.csv", sep=',')



# porcentagem(total, gênero)
#              ↑       ↑
#           quantidade sexo
def porcentagem(total, gênero):

    #train[train["Sex"] == "male"]     |||||     Dentro da tabela train, me dê somente os passageiros cujo Sex seja male.
    #train[train["Sex"] == gênero]["PassengerId"]     |||||     Filtre apenas o gênero desejado e, depois, pegue a coluna PassengerId.
    #train[train["Sex"] == gênero]["PassengerId"].count()   |||||     Conte quantos passageiros existem daquele gênero."
    #round(..., 2)     |||||     Deixe duas casas decimais.
    #f'{...}%'     |||||     Esse f permite colocar valores dentro de uma string.
    #o sinal de + significa "juntar" (concatenar) textos.
    return f'{round(((train[train["Sex"] == gênero]["PassengerId"].count()/total)*100), 2)}%'

total = train["PassengerId"].count()

#"Homens no titanic: " + "64.76%"
print("Homens no titanic: " + porcentagem(total, "male"))
print("Mulheres no titanic: " + porcentagem(total, "female"))