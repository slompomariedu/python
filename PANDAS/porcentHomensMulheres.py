import pandas as pd
trem = pd.read_csv('train.csv')

homens = trem["Sex"] == "male"

print(homens)
