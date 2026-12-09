import numpy as np
import pandas as pd
def min_max_scaling(arr):
    arr = np.array(arr)
    minimum = arr.min()
    maximum = arr.max()
    if minimum == maximum :
        return np.zeros_like(arr)
    else :
        scaled = (arr-minimum)/(maximum-minimum)
        return scaled
marks = [60,70,80,90,100]
print(min_max_scaling(marks))
study_hours = [2,4,6,8,10]
print(min_max_scaling(study_hours))
print(min_max_scaling([5,5,5,5]))  
def standardization(arr) :
    arr = np.array(arr)
    mean = np.mean(arr)
    std = np.std(arr)
    if std == 0 :
        return np.zeros_like(arr)
    else :
        standardized = (arr-mean)/std
        return standardized
print(standardization(marks))  
data = [10,20,30,40,50]
print(data)
print(min_max_scaling(data))
print(standardization(data))
arr = np.array(data)
print(np.mean(arr))
print(np.std(arr))
#If we multiply dataset by 10 , min-max scaling returns the same result . Mathematically , mean and standard deviation will change and factor of 10 is cancelled during min-max scaling.
