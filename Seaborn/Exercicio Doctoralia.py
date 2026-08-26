import seaborn as sns
import pandas as pd
import matplotlib.pyplot as plt

doctoralia = pd.read_csv("202210_doctoralia_br.csv", sep=",")

# doctoralia["price"]=doctoralia["price"].fillna("150")
# print(doctoralia["price"])

# def returnstr(linha):
#     return int(linha["price"])

# doctoralia["prices"] = doctoralia.apply(returnstr, axis=1)
# doctoralia = doctoralia.drop(columns=["price"])
# doctoralia.to_csv("202210_doctoralia_br.csv", index=False)

medias = []
regioes = []
# print(doctoralia.dtypes)

for i in (doctoralia["region"].unique()):
    medias.append(round(float(doctoralia[doctoralia["region"] == i]["prices"].mean()), 2))
    regioes.append(i)

print(medias)

sns.lineplot(x=regioes, y=medias,  errorbar=None)
plt.xticks(rotation=90)
#grafico de linha sem aquela média lá
plt.show()