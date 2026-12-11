import numpy as np
def mean_absolute_error(y_actual , y_predicted):
    y_actual = np.array(y_actual)
    y_predicted = np.array(y_predicted)
    if y_actual.size == 0 or y_predicted.size==0:
        raise ValueError("Arrays cannot be empty")
    if y_actual.shape != y_predicted.shape :
        raise ValueError("Should be of same shape")
    return np.mean(np.abs(y_actual-y_predicted))
def mean_squared_error(y_actual,y_predicted):
    y_actual = np.array(y_actual)
    y_predicted = np.array(y_predicted)
    if y_actual.size == 0 or y_predicted.size==0:
         raise ValueError("Arrays cannot be empty")
    if y_actual.shape != y_predicted.shape :
        raise ValueError("Should be of same shape") 
    return np.mean((y_actual-y_predicted)**2)
def r2_score(y_actual,y_predicted):
    y_actual = np.array(y_actual)
    y_predicted = np.array(y_predicted)
    if y_actual.size == 0 or y_predicted.size==0:
        raise ValueError("Arrays cannot be empty")    
    if y_actual.shape != y_predicted.shape :
        raise ValueError("Should be of same shape")
    ss_res = ((y_actual-y_predicted)**2).sum()
    ss_tot = ((y_actual-np.mean(y_actual))**2).sum()
    if ss_tot == 0 :
        raise ValueError("Undefined for constant actual values")
    return 1-(ss_res/ss_tot)
if __name__ == "__main__" :
    y_actual = np.array([10, 10, 10, 10, 10])
    y_predicted = np.array([10, 10, 10, 10,10])
    print(mean_absolute_error(y_actual,y_predicted))    
    print(mean_squared_error(y_actual,y_predicted))
    print(r2_score(y_actual,y_predicted))