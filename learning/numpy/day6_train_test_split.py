import numpy as np
def train_test_split(X,y,test_size=0.2,random_state=42):
    if len(X) != len(y) :
        raise ValueError("X and y must have same number of observations")
    if not 0 < test_size < 1 :
        raise ValueError("test_size must be between 0 and 1") 
    X = np.array(X)
    y = np.array(y)
    indices = np.arange(len(X))
    rng = np.random.default_rng(random_state)
    rng.shuffle(indices)
    split = int((1-test_size)*len(X))
    train_indices = indices[:split]
    test_indices = indices[split:]
    X_train = X[train_indices]
    X_test = X[test_indices]
    y_train = y[train_indices]
    y_test = y[test_indices]
    return X_train,X_test,y_train,y_test
def fit_standardization(X_train):
    mean = np.mean(X_train,axis=0)
    std = np.std(X_train,axis=0)
    std = np.where(std==0,1,std)
    return mean , std
def transform_standardization(X,mean,std):
    return (X-mean)/std
if __name__ == "__main__":
    X = np.array([[2,50],
              [4,60],
              [6,70],
              [8,80],
              [10,90],
              [12,100],
              [14,110],
              [16,120],
              [18,130],
              [20,140]
    ])
    y = np.array([1,2,3,4,5,6,7,8,9,10])
    X_train,X_test,y_train,y_test = train_test_split(X,y)
    print(X_train)
    print(X_test)
    print(y_train)
    print(y_test)
    mean , std = fit_standardization(X_train)
    X_train_scaled = transform_standardization(X_train , mean , std)
    X_test_scaled = transform_standardization(X_test,mean,std)
    print(X_train_scaled)
    print(X_test_scaled)
#First , if we allow std = 0 for constant features , it will throw divide by zero error . Second , constant features also contribute to correlation so taking their std = 1 will scale them.
    X2_train = np.array([[10,5],
                     [20,5],
                     [30,5],
                     [40,5]
    ])
    print(np.mean(X2_train,axis=0))
    print(np.std(X2_train,axis=0))