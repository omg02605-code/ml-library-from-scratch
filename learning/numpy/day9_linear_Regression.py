import numpy as np
def predict(X,w,b):
    return w*X + b
def compute_cost(y_actual,y_predicted):
     error = y_actual-y_predicted
     return np.mean(error**2)
def compute_gradients(X,y_actual,y_predicted):
     n = len(X)
     error = y_actual-y_predicted
     weight_gradient = -(2/n)*np.sum(X*error)
     bias_gradient = -(2/n)*np.sum(error)
     return weight_gradient , bias_gradient
def update(learning_rate,w,b,weight_gradient,bias_gradient):
     w = w-(learning_rate*weight_gradient)
     b = b-(learning_rate*bias_gradient)
     return w , b
X = np.array([1,2])
y_actual = np.array([4,6])
w = 2
b = 1
print(predict(X,w,b))
y_predicted = predict(X,w,b)
print(compute_cost(y_actual,y_predicted))
print(compute_gradients(X,y_actual,y_predicted))
learning_rate = 0.1
weight_gradient , bias_gradient = compute_gradients(X,y_actual,y_predicted)
w , b = update(learning_rate,w,b,weight_gradient,bias_gradient)
print("New predictions : ",predict(X,w,b))
y_predicted_2 = predict(X,w,b)
print("New cost : ",compute_cost(y_actual,y_predicted_2))
def train(X,y,w,b,learning_rate,epochs):
     for i in range(epochs) :
         y_predicted = predict(X,w,b)
         weight_gradient , bias_gradient = compute_gradients(X,y,y_predicted)
         w,b = update(learning_rate,w,b,weight_gradient,bias_gradient)
         y_predicted = predict(X,w,b) 
         cost = compute_cost(y,y_predicted)
         if(i%100==0):
              print("Cost :",cost)
     return w,b
X = np.array([1,2,3,4,5])
y = np.array([5,7,9,11,13])
w = 0
b = 0
learning_rate = 0.01
epochs = 1000
print(train(X,y,w,b,learning_rate,epochs))          