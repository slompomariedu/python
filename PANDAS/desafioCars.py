import pandas as pd

carros = pd.read_csv("S:/COM/Human_Resources/01.Engineering_Tech_School/02.Internal/4 - Aprendizes/3 - Manufatura/3 - Manufatura 2025/3° Período/Alunos/Maria Eduarda Slompo/1- PYTHON/PANDAS/Cars93_miss.csv")
carros = pd.read_csv("S:/COM/Human_Resources/01.Engineering_Tech_School/02.Internal/4 - Aprendizes/3 - Manufatura/3 - Manufatura 2025/3° Período/Alunos/Maria Eduarda Slompo/1- PYTHON/PANDAS/Cars93_miss.csv", sep=",")

carros = carros[carros["Passengers"]==5]
carros = carros.sort_values(by="MPG.city", ascending=False).head(10)
carros = carros.sort_values(by="Price").head(5)

print(carros.head())







