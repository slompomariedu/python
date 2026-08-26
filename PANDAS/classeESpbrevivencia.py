import pandas as pd
titanic = pd.read_csv('titanic.csv')

relatorio = titanic[((titanic["Pclass"]== 1) & (titanic["Survived"] == 1) | (titanic["Pclass"]== 3) & (titanic["Survived"] == 0))]

print(relatorio)