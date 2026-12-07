marks = [10,20,30,40,50]
even = 0
odd = 0
for i in range(len(marks)):
    if(marks[i]%2==0):
        even+=1
    else :
        odd += 1
print(even,odd)            
marks = [10,20,30,40,50]
max = marks[0]
min = marks[0]
for i in range(len(marks)):
    if(marks[i] > max) :
        max = marks[i]
    if(marks[i] < min) :
        min = marks[i]
print(max,min)            
marks = [10,20,30,40,50]
sum = 0
for i in range(len(marks)) :
    sum += marks[i]
print(sum)    
def mean(l) :
    if len(l) == 0 :
        return None
    sum = 0
    for i in range(len(l)):
        sum += l[i]
    avg = sum/len(l)
    return avg
marks = [10,20,30,40,50]
print(mean(marks))    
def variance(l) :
    if len(l) == 0 :
        return None
    avg = mean(l)
    sum = 0
    for i in range(len(l)):
        sum += (l[i] - avg)**2
    var = sum/len(l)
    return var
marks = [10,20,30,40,50]
print(variance(marks))   

def greater_than_mean(l) :
    if len(l) == 0 :
        return None
    avg = mean(l)
    nl = []
    for i in l :
        if(i > avg):
            nl.append(i)
    return nl
marks = [10,20,30,40,50]
print(greater_than_mean(marks))                    
def sort(l) :
    for i in range(len(l)) :
        for j in range(len(l)-i-1) :
            if(l[j] > l[j+1]) :
                t = l[i]
                l[i] = l[j]
                t = l[j]
    return l
def second_largest(l):
    l2 = sort(l)
    return l2[-2]
marks = [20,40,50,20,30]
print(second_largest(marks))
def second_largest2(l) :
    max = l[0]
    for i in l :
        if max < i :
            max = i
    l2 = []
    for j in l :
        if j != max :
            l2.append(j)
    max = l2[0]
    for k in l2 :
        if max < k :
               max = k
    return max
marks = [10,20,20,30,40,40]
print(second_largest2(marks))                        
def add_list(l1,l2):
    l3 = []
    if (len(l1) != len(l2)):
       return "Can't add these lists."
    else :
        for i in range(len(l1)) :
            l3.append(l1[i] + l2[i])
        return l3
a = [10,20,30,40,50]
b = [20,30,40,50,60]
print(add_list(a,b))         
def dot_product(l1,l2):
    sum = 0
    if (len(l1) == len(l2)):
        for i in range(len(l1)) :
            sum += (l1[i]*l2[i])
        return sum
    else :
        return None
a = [2,4,6]
b = [3,5,7]
print(dot_product(a,b))                
def statics(l):
    return (
        f"Mean : {mean(l)}\n"
        f"Variance : {variance(l)}\n"
        f"Standard deviation : {variance(l)**0.5}"
    )
marks = [10,20,30,40,50]
print(statics(marks))