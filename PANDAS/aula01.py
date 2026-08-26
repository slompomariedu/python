# import pandas as pd

# titanic = pd.read_csv("S:/COM/Human_Resources/01.Engineering_Tech_School/02.Internal/4 - Aprendizes/3 - Manufatura/3 - Manufatura 2025/3° Período/Alunos/Maria Eduarda Slompo/1- PYTHON/PANDAS/titanic.csv")

# titanic = pd.read_csv("S:/COM/Human_Resources/01.Engineering_Tech_School/02.Internal/4 - Aprendizes/3 - Manufatura/3 - Manufatura 2025/3° Período/Alunos/Maria Eduarda Slompo/1- PYTHON/PANDAS/titanic.csv", sep=",")




# #print dos 5 primeiros itens da lista
# print(titanic.head())
# print("\n===================================\n")

# #quantidade de linhas(891 nesse caso) e quantidade de colunas(12 nesse caso)
# print(titanic.shape) 
# print("\n===================================\n")

# #nome das colunas
# print(titanic.columns)
# print("\n===================================\n")

# #tipo de cada uma das colunas, como int64, str, float, ...
# print(titanic.dtypes)
# print("\n===================================\n")

# #checar coluna por coluna e identificar por True ou False quais são int64 (nesse caso)
# filtro_tipo_numerico = (titanic.dtypes == "int64")
# print(filtro_tipo_numerico)
# print("\n===================================\n")


# colunas_numericas = titanic.dtypes[filtro_tipo_numerico].index
# print(colunas_numericas)
# titanic[colunas_numericas].head()

# print("\n===================================\n")

# colunas_selecionadas = ["PassengerId","SibSp","Parch"]
# titanic[colunas_selecionadas].head()


# print("\n===================================\n")

# #nome de todas as colunas menos a ultima
# todas_colunas_menos_ultima = titanic.columns[:-1]
# print(todas_colunas_menos_ultima)
# titanic[todas_colunas_menos_ultima].head()
# print("\n===================================\n")

#  #Dataframe com a descrição apenas das colunas AGE e PCLASS
# print(titanic[['Age','Pclass']].describe())

# print("\n===================================\n")

# #pega todos as respostas da coluna "Embarked" e faz uma lista de todos sem repetir nenhum
# print(titanic["Embarked"].unique())

# print("\n===================================\n")

# #pega todos os itens em Age, faz uma lista com todos sem repetir e conta quantas vezes aparece na lista
# print(titanic["Age"].value_counts())

# print("\n===================================\n")

# y = titanic["Age"].fillna(titanic["Age"].mean())
# print(y.head(15))


#-------------------------------
# colunas_selecionadas = ["PassengerId","Survived","Parch"]
# titanic[colunas_selecionadas].head()

import pandas as pd

titanic = pd.read_csv('titanic.csv')

relatorio = titanic.groupby("Pclass").agg(Passageiros=("PassengerId","count"),Sobreviventes =("Survived","count"), TaxaSobrevivencia = ("Survived","mean"), IdadeMedia = ("Age","mean"), TarifaMedia = (""))
print(relatorio)