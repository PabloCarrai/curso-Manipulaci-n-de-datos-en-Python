import pandas as pd

df = pd.read_csv(
    "/home/ed/curso-Manipulaci-n-de-datos-en-Python/dia-4/CSV/AB_NYC_2019.csv", sep=","
)

print(df["neighbourhood"].value_counts().head(10).plot(kind="bar"))
