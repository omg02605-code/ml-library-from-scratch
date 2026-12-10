import numpy as np
def calculate(y_actual,y_predicted):
    tp,tn,fp,fn = 0,0,0,0
    y_actual = np.array(y_actual)
    y_predicted = np.array(y_predicted)
    if y_actual.shape != y_predicted.shape :
        raise ValueError("Should be of same shape")
    if y_actual.size == 0 or y_predicted.size == 0 :
        raise ValueError("Should not be empty")
    if not np.all(np.isin(y_actual,[0,1])) or not np.all(np.isin(y_predicted,[0,1])):
        raise ValueError("Label must be 0 or 1")
    for i in range(len(y_actual)):
        if y_actual[i] == y_predicted[i] :
            if y_predicted[i] == 1:
                tp += 1
            else :
                tn += 1
        else :
            if y_predicted[i] == 1:
                fp += 1
            else :
                fn += 1
    return tp,tn,fp,fn
def accuracy_score(y_actual,y_predicted):
    tp,tn,fp,fn = calculate(y_actual,y_predicted) 
    if tp+tn+fp+fn == 0 :
        raise ValueError("Cannot calculate accuracy for empty dataset")       
    return (tp+tn)/(tp+tn+fp+fn)
def precision_score(y_actual,y_predicted):
    tp,tn,fp,fn = calculate(y_actual,y_predicted)
    if tp+fp == 0:
        raise ValueError("Cannot calculate precision score")
    return tp/(tp+fp)
def recall_score(y_actual,y_predicted):
    tp,tn,fp,fn = calculate(y_actual,y_predicted)
    if tp+fn == 0:
        raise ValueError("Cannot calculate recall score")
    return tp/(tp+fn)
def f1_score(y_actual,y_predicted):
    precision = precision_score(y_actual,y_predicted)
    recall = recall_score(y_actual,y_predicted)
    if precision+recall == 0:
        raise ValueError("Cannot calculate F1 score")
    return (2*precision*recall)/(precision+recall)
y_actual = [1,0,1,0]
y_predicted = [1,0,1,0] 
print(accuracy_score(y_actual,y_predicted))
print(precision_score(y_actual,y_predicted))
print(recall_score(y_actual,y_predicted))
print(f1_score(y_actual,y_predicted))                  