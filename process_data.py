import pandas as pd
import os

#load data set
df=pd.read_csv("data/tips.csv")

#Simple processing(Version 1 data)
df["tip_percentage"] = df["tip"] / df["total_bill"]
df["high_tip"]= df["tip"] > 5

#Create processoed folder
os.makedirs("data/processed", exist_ok=True)

#Save processed data
df.to_csv("data/processed/processed_v2.csv", index=False)

print("Version 2 data processed")

