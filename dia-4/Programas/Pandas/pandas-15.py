import pandas as pd

df = pd.read_csv(
    "/home/ed/curso-Manipulaci-n-de-datos-en-Python/dia-4/CSV/data_corona_group.csv",
    sep=";",
)

# print(df)

# print(df.head())
# print(df.tail())
# print(df.shape)
# print(df.count())
# print(df.dtypes)
# print(type(df))
# print(df.columns)

df.drop(columns=["Date", "Last Update"], inplace=True)
# print(df.shape)

# print(df.isna().sum())
# print(df.info())
# print(df.describe())
print(df.describe().T)
