import pandas as P
df=P.read_csv("Sir Zahid/titanic.csv")

print("loaded data with row and couloms:-",df.shape)
print(df.head())

print ("\n Missing values per coulounm:-",df.isnull().sum())
ageMean=df["Age"].mean()
