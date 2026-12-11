import numpy as np
import pandas as pd
import sys
import os
sys.path.append(
    os.path.abspath(
        os.path.join(os.path.dirname(__file__),"..","numpy")
    )
)
from day6_train_test_split import train_test_split
from day6_train_test_split import fit_standardization
from day6_train_test_split import transform_standardization
from day7_regression_metrics import mean_absolute_error
from day7_regression_metrics import mean_squared_error
from day7_regression_metrics import r2_score
data = {
    "Student" : ["A","B","C","D","E","F","G","H","I","J"],
    "Study_hours" : [2,3,4,5,6,7,8,9,10,11],
    "Attendance" : [55,60,65,70,75,80,85,90,95,100],
    "Marks" : [42,48,55,60,68,74,82,88,94,98]
}
df = pd.DataFrame(data)
print(df.head(5))
print(df.shape)
print(df.describe())
print(df.dtypes)
print(df.isnull().sum())
X = df[["Study_hours","Attendance"]]
y = df["Marks"]
#"Student" is not a feature , it is a identifier.
#We have to train model to use "X" to predict "y" . This separation make learning simpler 
#The model will learn the labels as well leading to failure in training.
X_train , X_test , y_train , y_test = train_test_split(X,y)
print(X_train)
print(X_test)
print(y_train)
print(y_test)
mean , std = fit_standardization(X_train)
X_train_scaled = transform_standardization(X_train,mean,std)
X_test_scaled = transform_standardization(X_test,mean,std)
print(X_train_scaled)
print(X_test_scaled)
# We must use training statistics for test data to prevent data leakage
# and maintain consistent preprocessing.
print("Training mean : ",mean)
print("Training std : ",std)
print("Scaled Training mean : ",np.mean(X_train_scaled,axis=0))
print("Scaled Training std : ",np.std(X_train_scaled,axis=0))
y_actual = [60,70,80,90]
y_predicted = [62,68,85,85]
print(mean_absolute_error(y_actual,y_predicted))
print(mean_squared_error(y_actual,y_predicted))
print(r2_score(y_actual,y_predicted))
#If R2 score is negative , it is worse than simply predicting the mean of the actual values 