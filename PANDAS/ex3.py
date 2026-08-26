import os
os.system('cls')

import pandas as pd

gatos = pd.read_csv("cat_breeds_clean.csv", sep=';')


# A lista de todos os gatos da raça Angora.
angora = gatos[gatos["Breed"] == "Angora"]
print("\033[33mGatos raca Angora: \n\033[0m",angora)

# A lista de todos os gatos que moram em países da Europa.
europa = gatos[gatos["Country"].isin(["France", "UK", "Germany"])]
print("\n\033[34mGatos que moram em paises Europeus: \n\033[0m",europa)

# Os países dos gatos laranjas.
laranjas = gatos[gatos["Fur_colour_dominant"] == "red/cream"]
print("\n\033[35mOs países dos gatos laranjas:\033[0m",laranjas["Country"].unique())

# Razão entre o peso (Kg) e comprimento (m) dos gatos com mais de 6 meses de idade.
mais6 = gatos[gatos["Age_in_months"] > 6]
razao = mais6["Weight"] / (mais6["Body_length"] / 100 )
print("\n\033[36mA razão entre o peso (Kg) e comprimento (m) dos gatos com mais de 6 meses de idade:\n\033[0m",razao)

# A raça, idade e peso de todos os gatos machos.
machos = gatos[gatos["Gender"] == "male"]
colunasExpecificas = ["Breed","Age_in_years","Weight"]
print("\n\033[31mA raça, idade e peso de todos os gatos machos:\n\033[0m", machos[colunasExpecificas])

# A porcentagem do dia que cada gato Ragdoll passa dormindo (como string).
ragdoll = gatos[gatos["Breed"] == "Ragdoll"]
porcentagem = ((ragdoll["Sleep_time_hours"] / 24) * 100).round(2).astype(str) + "%"
print("\n\033[32mA porcentagem do dia que cada gato Ragdoll passa dormindo:\n\033[0m", porcentagem)

# A soma do comprimento de todos os gatos.
somaComprimento = gatos["Body_length"].sum()
print("\n\033[33mA soma do comprimento de todos os gatos:\033[0m",somaComprimento)

# A média de horas dormidas.
mediaSono = gatos["Sleep_time_hours"].sum()
print("\n\033[34mA média de horas dormidas:\033[0m",mediaSono)

# O peso total de todos os gatos entre 3 e 12 meses de idade.
faixaIdade = gatos[gatos["Age_in_months"].between(3, 12)]
somaPeso = faixaIdade["Weight"].sum()
print("\n\033[36mO peso total de todos os gatos entre 3 e 12 meses de idade:\033[0m", round(somaPeso, 2))

# A média da razão entre comprimento (cm) e idade dos gatos brancos e pretos da América do Norte
norte_america = gatos[gatos["Country"].isin(["USA", "Canada"]) & gatos["Fur_colour_dominant"].isin(["white", "black"])]
media_razao = ( norte_america["Body_length"] / norte_america["Age_in_months"]).mean()
print("\n\033[36mA média da razão entre comprimento (cm) e idade dos gatos brancos e pretos da América do Norte:\n\033[0m", round(media_razao, 2))