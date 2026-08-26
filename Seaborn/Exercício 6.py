import seaborn as sns
import pandas as pd
import matplotlib.pyplot as plt

flight = pd.read_csv("flights.csv")
flight = flight[flight["year"] == 1950]
sns.catplot(data=flight, x="passengers", y="month", hue="month", kind="bar")
plt.show()