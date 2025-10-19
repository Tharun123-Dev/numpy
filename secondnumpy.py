#indexing/accessing methods
import numpy as py
arr=[1,2,3,4,500,6,0,99]
np=py.array(arr) #converting the numpy array
print(np)

#where condition  same as if like conditioned based like
arr=[1,2,3,4,500,6,0,99]
np=py.array(arr) #converting the numpy array
print(py.where(np>50))# its  directly taken as a list and compare whole values without iterate and showned outputs as indexed
#so it is accessded vectorized

#examples even numbers

arr=[1,2,3,4,500,6,0,99]
np=py.array(arr) #converting the numpy array
print(py.where(np%2==0))

#for examples
print([1,2,3]*3)#--> scalar calculation so op as [1,2,3,1,2,3]
print(py.array([1,2,3]*3))#--->vector calculation because of op as [1,2,6]

#2. unique 
#[1,2,1,3,2,4,4,6]-->unique is 6
print(py.array([1,2,3,4,3,2,4,2,3,5,5,1]))
print(py.unique([1,2,3,4,3,2,4,2,3,5,5,1]))#it returns duplicate numbers

#3 dot method
#matrix multiplication---the number of rows in first matrix =no of cols in 2nd matrix
print(py.dot([1,3],[3,4]))#1d for 15 shownd
print(py.dot([[1,3],[3,4]],[[5,6],[7,8]]))

#4 transpose 
#----nothing but rows into colums and columns into rows
print(py.transpose([[1,2],
                    [3,4]]))

#inverse of matrix --solve systems of linear equations or transformations in graphics
#linear algebra import
from numpy.linalg import inv
print(py.linalg.inv([[1,2],[3,4]]))
print(py.linalg.inv([[1,2,3],[3,4,5],[8,9,6]]))#matrix should be a square matrix