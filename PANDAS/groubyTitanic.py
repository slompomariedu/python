import pandas as pd
titanic = pd.read_csv('titanic.csv')

relatorio = titanic.groupby("Pclass").agg(Passageiros=("PassengerId","count"))

#sobreviventes = dentro de titanic[em titanic[na classe"survived] for igual a 1]. agrupa com base no ("Pclass") no item["Survived"]. conta quantos
sobreviventes = titanic[titanic["Survived"] == 1 ].groupby("Pclass")["Survived"].count()
relatorio['Sobreviventes'] = sobreviventes

taxaSobrevivencia = round(titanic.groupby("Pclass")["Survived"].mean()*100,2)
relatorio['TaxaSobrevivencia'] = taxaSobrevivencia

idadeMedia = round(titanic.groupby("Pclass")["Age"].mean(),2)
relatorio['IdadeMedia'] = idadeMedia

tarifaMedia = round(titanic.groupby("Pclass")["Fare"].mean(),2)
relatorio['TarifaMedia'] = tarifaMedia

homens = titanic[titanic["Sex"] == 'male' ].groupby("Pclass")["Sex"].count()
relatorio['Homens'] = homens

mulheres = titanic[titanic["Sex"] == 'female' ].groupby("Pclass")["Sex"].count()
relatorio['Mulheres'] = mulheres
print("\n======================================= RELATÓRIO TITANIC ======================================\n")
print(relatorio)
print("\n============================ Classe com maior taxa de sobrevivência ============================")

