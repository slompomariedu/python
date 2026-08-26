import pandas as pd
titanic = pd.read_csv('titanic.csv', sep=",")

titanic = titanic.fillna("Não informado")

titanic = titanic[titanic["Embarked"] == "S"]
titanic = titanic[titanic["Pclass"] == 2]
titanic = titanic[titanic ["Age"] == 29]
titanic = titanic[titanic["Name"].str.contains("Anne")]
titanic = titanic[titanic["Sex"] == "female"



if titanic.empty:
    print("\nUsuario nao encontrado\n")

else:
    if titanic["Survived"].item() == 1:
        print(f"\nA mulher que ele esta procurando é {titanic['Name'].iloc[0]}, ela sobreviveu\n")
    else: 
        print(f"\nA mulher que ele esta procurando é {titanic['Name'].iloc[0]}, ela não sobreviveu\n")
