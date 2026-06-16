import pandas as pd

df= pd.read_csv("DAY6/student.csv")
print("-"*20)
print(df.head())
print("-"*20)
print(df.info())
print("-"*20)
print(df.describe())
print("-"*20)