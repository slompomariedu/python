import seaborn as sns
import pandas as pd
import matplotlib.pyplot as plt
tips = pd.read_csv("tips.csv",sep=';')

sns.displot(x=tips['total_bill'],data=tips,col="time",bins =13)
plt.show()
