
import pandas as pd
import os
data = {
    'Name':['Alice','Bob','Charlie'],
    'Age':[23,24,25],
    'City':['NYC','Mumbai','Delhi']

}

df= pd.DataFrame(data)

os.makedirs("data", exist_ok=True)
df.to_csv("data/sample.csv", index=False)
print("Data created!")

