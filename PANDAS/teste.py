import pandas as pd

titanic = pd.read_csv('titanic.csv')





filtro = (
    (titanic["Pclass"] == 1) & (titanic["Survived"] == 1) |
    (titanic["Pclass"] == 3) & (titanic["Survived"] == 0)
)
print(titanic[filtro].head())
# titanic['Homens'] = titanic['Sex'] == 'male'
# titanic['Mulheres'] = titanic['Sex'] == 'female'


# relatorio = titanic.groupby("Pclass").agg(
#     Passageiros=("PassengerId", "count"),
#     Sobreviventes=("Survived", "sum"),
#     TaxaSobrevivencia=("Survived", "mean"),
#     IdadeMedia=("Age", "mean"),
#     Homens=("Homens", "sum"),    
#     Mulheres=("Mulheres", "sum")  
# )
# relatorio = relatorio.round(2)

# relatorio["TaxaSobrevivencia"] = (relatorio["TaxaSobrevivencia"] * 100)
# classe = relatorio.sort_values(by= "TaxaSobrevivencia", ascending=False).head(1)
# print(relatorio)



# print(classe)
