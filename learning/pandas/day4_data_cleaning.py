import pandas as pd
import numpy as np

data = {
    "Name": [
        "Aman", "Riya", "Karan", "Neha",
        "Riya", "Arjun", "Simran", "Kabir"
    ],

    "Branch": [
        "CSE", "MnC", "ECE", "CSE",
        "MnC", None, "ECE", "CSE"
    ],

    "Marks": [
        85, 92, np.nan, 78,
        92, 105, 67, np.nan
    ],

    "Attendance": [
        90, 95, 80, np.nan,
        95, 88, 75, 82
    ],

    "Study_Hours": [
        5, 7, 4, 6,
        7, np.nan, 3, 5
    ]
}
df = pd.DataFrame(data)
#Call 105 as potential outlier not error
print(df)
print("\n FIRST FIVE ROWS")
print(df.head(5))
print("\n DATASET INFO")
df.info()
print("\n DATASET STATICS")
print(df.describe())
print("\n MISSING VALUES")
print(df.isnull().sum())
print("\nDUPLICATED VALUES")
print(df.duplicated().sum())
print("\n Missing values in every columns are : ")
print(df.isnull().sum())
df["Branch"] = df["Branch"].fillna(df["Branch"].mode().iloc[0])
df["Marks"] = df["Marks"].fillna(df["Marks"].median())
df["Study_Hours"] = df["Study_Hours"].fillna(df["Study_Hours"].median())
df["Attendance"] = df["Attendance"].fillna(df["Attendance"].mean())
if df.isnull().sum().sum() == 0 :
    print("No missing value")
else :
    print("Missing Value")    
print("Number of duplicated values : ")
print(df.duplicated().sum())   
df = df.drop_duplicates()
print(df) 
print(df.duplicated().sum())
print(len(df))
Q1 = df["Marks"].quantile(0.25)
Q3 = df["Marks"].quantile(0.75)
IQR = Q3-Q1
lower = Q1-(1.5*IQR)
upper = Q3+(1.5*IQR)
outlier = df[(df["Marks"]<lower) | (df["Marks"]>upper)]
print(outlier)
Q1 = df["Attendance"].quantile(0.25)
Q3 = df["Attendance"].quantile(0.75)
IQR = Q3-Q1
lower = Q1-(1.5*IQR)
upper = Q3+(1.5*IQR)
outlier = df[(df["Attendance"]<lower) | (df["Attendance"]>upper)]
print(outlier)
#Outliers also contribute to statics and significantly affect the correlation . They can be true as well.
print(df.dtypes)
print(df["Branch"].unique())
print(df["Branch"].value_counts())
df["Branch_code"] = df["Branch"].replace({
    "CSE" : 0,
    "MnC" : 1,
    "ECE" : 2
})
df["Branch_code"] = df["Branch_code"].astype(int)
print(df[["Branch","Branch_code"]])
print(df.dtypes)
import numpy as np
import pandas as pd
data = {
    "Name" : ["A","B","C","D","E","F","A"],
    "Branch" : ["CSE","ECE","MnC","CSE","ECE",np.nan,"CSE"],
    "Marks" : [80,np.nan,95,70,110,85,80],
    "Attendance" : [90,85,np.nan,75,95,80,90]
}
df = pd.DataFrame(data)
print(len(df))
print(df.isnull().sum())
df["Branch"] = df["Branch"].fillna(df["Branch"].mode().iloc[0])
df["Marks"] = df["Marks"].fillna(df["Marks"].median())
df["Attendance"] = df["Attendance"].fillna(df["Attendance"].median())
df = df.drop_duplicates()
Q1 = df["Marks"].quantile(0.25)
Q3 = df["Marks"].quantile(0.75)
IQR = Q3-Q1
lower = Q1 - 1.5*IQR
upper = Q3 + 1.5*IQR
outlier = df[(df["Marks"]<lower)|(df["Marks"]>upper)]
print(outlier)
df["Branch_Code"] = df["Branch"].replace({
    "CSE" : 0,
    "MnC" : 1,
    "ECE" : 2
})
df["Branch_Code"] = df["Branch_Code"].astype(int)
df["Performance"] = "Needs Improvement"
df.loc[(df["Marks"]>=75)&(df["Marks"]<90),"Performance"] = df["Performance"].replace("Needs Improvement","Good")
df.loc[df["Marks"]>=90,"Performance"] = df["Performance"].replace("Needs Improvement","Excellent")
print(len(df))
print(df)
#Deleting outlier will affect correlation and statistics