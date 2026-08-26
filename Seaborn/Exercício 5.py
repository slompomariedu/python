import seaborn as sns
import pandas as pd
import matplotlib.pyplot as plt

tips = pd.read_csv("tips.csv", sep=";")

sns.catplot(data=tips, x="day", y="tip", hue="sex", kind="violin", split=True)
plt.show()