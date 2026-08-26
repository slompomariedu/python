import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('consumo_de_energia_cidades.csv')
df=df[df["Cidade"]== "Campinas"]


print(df)

plt.plot(df.Mes,df['Consumo_Residencial'],marker='o', label = 'Consumo Residencial')
plt.plot(df.Mes,df['Consumo_Comercial'],marker='o', label = 'Consumo Comercial')
plt.title('Consumo de Energia em Campinas por Mês')
plt.xticks(rotation= 'horizontal')
plt.xlabel("Mes")
plt.ylabel("Consumo de Energia(MWh)")
plt.legend()






plt.show()
