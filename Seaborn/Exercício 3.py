import seaborn as sns
import pandas as pd
import matplotlib.pyplot as plt

tips = pd.read_csv("tips.csv", sep=";")

tips.drop("sex", axis=1, inplace=True)
tips.drop("smoker", axis=1, inplace=True)
tips.drop("day", axis=1, inplace=True)
tips.drop("time", axis=1, inplace=True)
tips.drop("Percentual Gorjeta", axis=1, inplace=True)
tips.drop("Pagante (Bom/Ruim)", axis=1, inplace=True)

sns.heatmap(tips.corr(), annot=True)
plt.show()