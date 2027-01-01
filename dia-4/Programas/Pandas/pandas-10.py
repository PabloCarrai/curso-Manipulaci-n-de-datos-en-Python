import pandas as pd

df = pd.read_csv(
    "/home/ed/curso-Manipulaci-n-de-datos-en-Python/dia-4/CSV/AB_NYC_2019.csv", sep=","
)


df.fillna({"reviews_per_month": 0}, inplace=True)
print(df.count())
