import seaborn as sns
import pandas as pd
import matplotlib.pyplot as plt

tips = pd.read_csv("tips.csv", sep=";")

sns.catplot(x="day", y="total_bill", kind="box", hue="smoker", data=tips)
plt.show()