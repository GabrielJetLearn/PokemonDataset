import pandas as pd
import numpy as np
# Pokemon JetLearn

data = pd.read_csv('pokemon.csv')

#print(data.info())
#print(data.shape)
#print(data.head(5))
#print(data[["Name", "Speed"]])

#print(data.dtypes)

print(data["Speed"].min())
print(data["Speed"].mean())
print(data["Speed"].max())

#print(data.describe())

#print(data.columns)

# v = data[(data["Name"]) & (data["Legendary"] == "True")]