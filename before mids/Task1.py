import pandas as pd
df= pd.read_csv("demo_dataset.csv")
print("loaded data",df)
print("duplicated count",df.duplicated())
print("duplicated values",df[df.duplicated])
df=df.drop_duplicates()
print("Removing duplicates",df)
print("values having mid marks above then",df.loc[(df["MidMarks"]>18),"MidMarks"])
