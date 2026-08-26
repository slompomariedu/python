import seaborn as sns
import pandas as pd
import matplotlib.pyplot as plt

pokemon = pd.read_csv("Pokemon.csv", sep=",")
sns.relplot(x='Generation', y='Type 1', hue = 'Legendary', data = pokemon)
pokemon = pokemon[(pokemon["Type 1"] == "Grass") | (pokemon["Type 1"] == "Fire") | (pokemon["Type 1"] == "Water")]
pokemon = pokemon[(pokemon["Attack"] < 80)]
sns.relplot(x="Type 1", y="Attack", hue="Generation", data=pokemon, size = "Generation")

plt.show()

pokemon = pd.read_csv("Pokemon.csv", sep=",")
pokemon = pokemon[(pokemon["Type 1"] == "Grass") | (pokemon["Type 1"] == "Fire") | (pokemon["Type 1"] == "Water")]
sns.catplot(x="Generation", data=pokemon, kind="count", hue="Type 1")
plt.show()

