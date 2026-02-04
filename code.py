import pandas as pd 

data = pd.read_csv("./encoding_practice_data.csv")

cols = data.columns

for col in cols:
    print(data[col].nunique())
