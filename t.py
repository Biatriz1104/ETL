import pandas as pd

df = pd.read_csv("ids.csv")
user = pd.read_json("users.json")

for id in df:
    print(id)