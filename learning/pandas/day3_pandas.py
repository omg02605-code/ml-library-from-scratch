import pandas as pd
import numpy as np
data = {
    "Name" : ["A","B","c","D","E","F"],
    "Age" : [18,19,18,20,19,21],
    "Marks" : [85,92,67,95,78,88],
    "Study_hours" : [4,6,2,8,3,5],
    "Branch" : ["CSE","ECE","MnC","CSE","MnC","ECE"]
}
df = pd.DataFrame(data)
print(df)
print(df.iloc[0:3])
print(df.columns)
print(df.index)
print(df.loc[0:6,["Name","Marks"]])
print(df.iloc[2])
print(df[df["Marks"]>80])
print(df[df["Study_hours"]>=5])
print(df[(df["Marks"]>80)&(df["Study_hours"]>=5)])
print(np.mean(df["Marks"]))
print(df.describe())
print(df.shape)
print(df.sort_values(by="Marks",ascending=False))
print(df.sort_values(by="Age"))
print(df.groupby("Branch")["Marks"].mean())
print(df.groupby("Branch")["Marks"].max())
print(df.groupby("Branch")["Marks"].min())
print(df.groupby("Branch")["Study_hours"].mean())
df["Passed"] = df["Marks"] >= 40
print(df)
df2 = df[df["Marks"]>=85]
print(df2.sort_values(by="Marks",ascending=False))
data = {
    "Name": ["A", "B", "C", "D", "E", "F"],
    "Age": [18, 19, np.nan, 20, np.nan, 21],
    "Marks": [85, np.nan, 67, 95, 78, np.nan],
    "Study_hours": [4, 6, 2, np.nan, 3, 5],
    "Branch": ["CSE", "ECE", "MnC", None, "MnC", "ECE"]
}

df = pd.DataFrame(data)
print(df.isnull())
print(df.isnull().sum())
print(df.isnull().sum().sum())
Avg_age = df["Age"].mean()
df["Age"] = df["Age"].fillna(Avg_age)
print(df)
median_marks = df["Marks"].median()
df["Marks"] = df["Marks"].fillna(median_marks)
print(df)
Avg_study = df["Study_hours"].mean()
df["Study_hours"] = df["Study_hours"].fillna(Avg_study)
print(df)
mode_branch = df["Branch"].mode().iloc[0]
df["Branch"] = df["Branch"].fillna(mode_branch)
print(df)
if df.isnull().sum().sum() == 0 :
    print("No missing Value")
else :
    print("Missing value")    
data = {
    "Name" : ["A","B","c","D","E","F","G","H"],
    "Branch" : ["CSE","MnC","ECE","CSE","MnC","CSE","ECE","MnC"],
    "Marks" : [80,78,67,90,69,56,79,82]
}
df = pd.DataFrame(data)
df.to_csv("students.csv",index=False)
df2 = pd.read_csv("students.csv")
print(df2[0:5])
print(df2.shape)
print(df2.columns)
avg_marks = df2["Marks"].mean()
print(df2["Marks"].mean())
print(df2[df2["Marks"]>avg_marks])
df3 = df2[df2["Marks"]>avg_marks]
df3.to_csv("top_students.csv",index=False)
import pandas as pd

data = {
    "Name": ["A","B","C","D","E","F",
             "G","H","I","J","K","L"],

    "Branch": ["MnC","CSE","ECE","MnC","CSE","ECE",
               "MnC","CSE","ECE","MnC","CSE","ECE"],

    "Marks": [85,92,76,90,78,88,72,95,68,81,85,91],

    "Study_hours": [6,8,5,9,5,7,4,9,3,6,7,8]
}

df = pd.DataFrame(data)
print(df.groupby("Branch")["Marks"].mean())
print(df.groupby("Branch")["Marks"].idxmax())
print(df.sort_values(by="Marks",ascending=False))
print(df["Study_hours"].corr(df["Marks"]))
print(df.sort_values(by="Marks",ascending=False).groupby("Branch",as_index=False).head(2))