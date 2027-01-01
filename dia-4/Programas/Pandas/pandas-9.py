import pandas as pd

df = pd.read_csv(
    "/home/ed/curso-Manipulaci-n-de-datos-en-Python/dia-4/CSV/AB_NYC_2019.csv", sep=","
)

columns_to_drop = ["id", "host_name", "last_review"]
df.drop(columns_to_drop, axis="columns", inplace=True)
print(df.shape)
