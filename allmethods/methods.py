#Numerical Python is a powerful Python library used to perform fast mathematical operations on arrays.
import numpy as nani
#creation methods
#1 np.array()
#1d
print(nani.array([1,2,3]))
#3d
print(nani.array([[[1,2,3],[2,3,4],[1,3,4]]]))
#2d
print(nani.array([[1,2],[3,4]]))

#2 np.zeros
print(nani.zeros(3))
print(nani.zeros((2,2),dtype=int))#for removing dot
print(nani.zeros((1,5)))


#3 np.ones()
print(nani.ones(3))
print(nani.ones((2,2),dtype=int))#for removing dot
print(nani.ones((1,5)))

#4 np.arange()
print(nani.arange(1,20))
print(nani.arange(3))
print(nani.arange(1,5))
print(nani.arange(1,10,2))
print(nani.arange(10,0,-2))

#5 np.linspace()
print(nani.linspace(0,10,10))
print(nani.linspace(1,10,4))
print(nani.linspace(5,6,3))


#math methods
#6 np.sum()
print(nani.sum([1,2,3]))
print(nani.sum([[1,2],[3,4]]))
print(nani.sum([[1,2],[3,5]],axis=1))

#7 np.mean()
print(nani.mean([1,2,3]))
print(nani.mean([[1,2],[3,4]]))
print(nani.mean([[1,2],[3,5]],axis=0))

#8 meadian
print(nani.median([1,2,3]))
print(nani.median([[1,2],[3,4]]))
print(nani.median([[1,2],[3,5]],axis=1))
print(nani.median([1,2,3,4,5,6,7,4,5]))

#array operation methods
#9 np.reshape()
print(nani.reshape([1,2,3,4],(2,2)))
print(nani.reshape([1,2,3,4,5,6,7,8,9],(3,3)))
print(nani.reshape(nani.arange(12),(2,2,3)))

#10 np.flatten()
print(nani.array([[1,2],[3,5]]).flatten())
print(nani.array([[5],[6]]).flatten())
print(nani.array([[[1,2,3],[4,3,2],[4,4,3]]]).flatten())

#11 np.concatenate((a,b),axis)
a=nani.array([1,2])
b=nani.array([3,4])
print(nani.concatenate((a,b)))

a=nani.array([1,2])
b=nani.array([3,4])
print(nani.concatenate((a,b),axis=0))

#indexing and logical methods
#12 np.where(condition)
a=nani.array([12,3,34,5,3,3,2,89,700])
print(nani.where(a>10))
print(nani.where(a<10))
print(nani.where(a%10==0))

#13 np.unique()
print(nani.unique([1,2,3,1,2,4,5,4,6,7]))
print(nani.unique([[1,2],[3,4]]))
print(nani.unique([[[1,2,3],[3,4,5],[4,5,6]]]))

#14 np.clip(arr,min,max)
a=nani.array([10,20,30])
print(nani.clip(a,15,25))

b = nani.array([-5, 0, 5, 10])
print(nani.clip(b, 0, 8))

# Linear algebra Methods
#15 np.dot()
print(nani.dot([1,2],[1,3]))
print(nani.dot([1,2,4],[4,5,7]))

#16 np.transpose
print(nani.transpose([[1, 2], [3, 4]]))
print(nani.transpose([[1, 2, 3]]))
print(nani.transpose([[5], [6]]))

#17 np.linalg.inv()
from numpy.linalg import inv
print(inv([[1,2],[3,4]]))
print(inv([[1,7],[3,4]]))
print(inv([[[1,2,8],[2,3,9],[2,3,4]]]))

# Random numbers methods
#18 np.random.rand()
print(nani.random.rand(3))
print(nani.random.rand(2,5))
print(nani.random.rand(1,7))

#19 np.random.randint(start,stop,size)
print(nani.random.randint(1,10))
print(nani.random.randint(1,10,size=3))
print(nani.random.randint(0,2, size=(2,2)))

#20 np.random.randn()
print(nani.random.randn(4))
print(nani.random.randn(4,6))

# array properties
#21 .shape
print(nani.array([[1,2,3],[6,8,7]]).shape)
print(nani.array([[1,2],[6,8]]).shape)
print(nani.array([[1],[6]]).shape)

#22 .ndim
print(nani.array([[1,2],[6,8]]).ndim)
print(nani.array([1,6]).ndim)
print(nani.array([[[1], [2]], [[3], [4]]]).ndim)

#23 .size 
print(nani.array([[1,2],[6,8]]).size)
print(nani.array([[[1], [2]], [[3], [4]]]).size)
print(nani.array([1,2,3,4,5,6,7]).size)


