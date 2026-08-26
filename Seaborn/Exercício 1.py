import seaborn as sns
import pandas as pd
import matplotlib.pyplot as plt

tips = pd.read_csv("tips.csv", sep=";")

sns.histplot(x="total_bill", data=tips, hue="sex", kde=True)
plt.show()