import seaborn as sns
import pandas as pd
import matplotlib.pyplot as plt

tips = pd.read_csv("tips.csv", sep=";")
casinhas = pd.read_csv("house_prices.csv", sep=",")

# gráfico de dispersão 

# sns.relplot(x="total_bill", y="tip", hue="day", data=tips)
# sns.relplot(x="total_bill", y="tip", style="smoker", data=tips)
# sns.relplot(x="total_bill", y="tip", size="servings", data=tips)

# x, y padrão e o data é de qual dataframe ele vai puxar a informação
# as cores vão ser diferenciadas pelo parametro "hue"
# o marcador é definido pela coluna dos fumantes ou não fumantes
# o size vai mudar o tamanho da bolinha de acordo com a qtd de pessoas na mesa

# plt.show()

# sns.relplot(x="total_bill", y="tip", col="time", hue="time", size="servings", style="sex", palette=["b", "r"], sizes=(10, 100), data=tips)

# col ta separando oq seria um gráfico em dois a partir da classificação na coluna "time"
# o hue aqui ta só pra diferenciar as cores dos gráficos
# e o palette pra completar o hue definindo as duas possíveis cores como azul e vermelho
# e o sizes pro tamanho da figura (nesse caso funciona sem ele tbm)

# sns.relplot(x="total_bill", y="tip", col="time", row="sex", hue="day", sizes=(10, 100), data=tips)
# # só adicionou o parametro rows pra ter além de mais colunas mais linhas tbm, e tirou alguns outros parametros
# plt.show()

k = ["Thur", "Fri", "Sat", "Sun"]
tips["day"] = sorted(tips.day, key=k.index)
# isso aqui era só pra ordenar os dias 

# sns.relplot(x="day", y="total_bill", data=tips, kind="line")
# o kind line é pra definir como gráfico de linha com a parte mais clara sendo a amplitude dos valores e a linha é a média
# plt.show()

# sns.lineplot(x="day", y="total_bill", data=tips, hue="sex", style="sex", errorbar=None)
# grafico de linha sem aquela média lá
# plt.show()

# gráficos para dados categóricos

# sns.catplot(x="day", y="total_bill", data=tips, hue="day")
# plt.show()

# sns.catplot(x="day", y="total_bill", data=tips, hue="day", kind="box")
# 25, 25, 25, 25
# plt.show()

# sns.catplot(x="day", y="total_bill", data=tips, kind="violin", hue="day")
# concentração de dados e mostrada por onde o violino é mais gordinho
# plt.show()

# histograma

# sns.histplot(tips["total_bill"], kde=True)
# histograma -> kde=True é pra ter a linha
# plt.show()

# plot junto com hist

# sns.jointplot(x="total_bill", y="tip", data=tips, kind="hex")
# kind="hex" -> onde tem mais coisa o hexágono fica mais preto
# plt.show()

#sns.catplot(x="day", data=tips, kind="count", hue="day")
#tipo um gráfico de barras que o y ta sendo definido pelo kind="count"
#plt.show()

# sns.catplot(x="day",hue="sex", data=tips, col="smoker", kind="count")
# mesma ideia do de cima só que separando em dois gráicos, e as barras dos dias estão separadas em duas que estão relacionadas ao gênero
# plt.show()

# sns.pairplot(tips)
# todas as colunas com todas as colunas (bem big enorme)
# plt.show()

# casinhas.drop("date", axis=1, inplace=True)
# figura = plt.figure(figsize=(20, 20))
# sns.heatmap(casinhas.corr(), annot=True)
# plt.show()
