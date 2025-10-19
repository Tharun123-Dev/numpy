import numpy as np
#. means inside that left side are there
#using array we take the array 
#
# #1 dimensional
# x=np.array([1,2,3])
# print(x)

#2 dimensional array
x=np.array([[1],[2],[3]])
print(x)
print(type(x))
print(np.ndim(x))

#shape of array
ip=[
    [1,2,3],
    [2,3,4],
    [4,5,6],
]
print(np.shape(ip))

#op is 3x3 in tuple 3 rows 3 columns

ip=[
    [1,2,3],
    [2,3,4],
    [4,5,6],
    [3,4,5]
]
print(np.shape(ip))  
#op is 4,3 4 rows and 3 colums

#size of an array---total number of values of an array
ip=[
    [1,2,3],
    [2,3,4],
    [4,5,6],
    [3,4,5]
]
print(np.size(ip)) 

#data type of elements like one type whether when we given
ip=[
    [1,2,3],
    [2,3,4],
    [4,5,6],
    [3,4,5],
]
import numpy as np

arr= [
    [1, 2, 3],
    [2, 3, 4],
    [4, 5, 6],
    [3, 4, 5],
]

arr = np.array(ip)
print(arr)
print(arr.dtype)

#no strings are take
#when we give int and float then taken floats only
#string and float is then take characters


#itemsize --size in bytes of each element