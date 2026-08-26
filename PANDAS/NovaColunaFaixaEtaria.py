import pandas as pd
titanic = pd.read_csv('titanicFaixaEtaria.csv', sep=",")

def categoriaIdade(linha):
    
    if (linha["Age"] <= 12):
        return "Crianca"
    elif ((linha["Age"]>= 13) & (linha["Age"]<= 17)):
        return "Adolescente"
    elif ((linha["Age"]>= 18) & (linha["Age"]<= 60)):
        return "Adulto"
    elif (linha["Age"] >= 60):
        return "Idoso"
    else: 
        return "Não identificado"
    
nova_coluna = titanic.apply(categoriaIdade, axis=1)


titanic["FaixaEtaria"] = nova_coluna

print(titanic)

titanic.to_csv ("titanicFaixaEtaria.csv", index = False)

vivos = titanic(titanic[titanic["Sex"] == "female"] )