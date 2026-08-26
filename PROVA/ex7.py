import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('consumo_de_energia_cidades.csv')
total_por_estado = df["Temperatura_Media"]
plt.hist(total_por_estado,ec='black',color='lightblue')

plt.title('Distribuicao da Temperatura Média nas Cidades')
plt.xticks(rotation= 'horizontal')
plt.xlabel("Temperatura Média(C)")
plt.ylabel("Frequencia")
plt.show()