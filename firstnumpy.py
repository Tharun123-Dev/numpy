#creating an array
# print((1,2,3,4,5))
import numpy as np
#creation
arr1=np.array((1,2,3,4,5))
print(arr1)


# for time because fast calculation
import time
start=time.time()
for i in range (100000):
    i*2
print("time taken",time.time()-start)


#using numpy
start=time.time()
num_arr=np.arange(100000)*2
print("time taken",time.time()-start)

#Array methods
#1.creating array
arr=np.arange(5000)
print(arr)

#1d
print(np.array([1,2,3]))
#2d
print(np.array([[1,2],[3,4]]))

#2 np.zeros(shape)
print(np.zeros(3))# it is for zeros print
print(np.zeros(6)) # in outpust shows like float 0. 0. 0.
print(np.zeros(5,dtype=int)) # convert to integer
# print(np.zeros((3,30),dtype=int))

#3 np.ones(shape)
print(np.ones(4,dtype=int))
print(np.ones((5,6),dtype=int))#dimensions for that

#4 np.linspace(start, stop, num)
#---evenly spaced numbers between two limits
print(np.linspace(2,51,2)) #start #stop #part/step value
print(np.linspace(2,51,5)) #start #stop #part/step value
print(np.linspace(2,51,10)) #start #stop #part/step value  # it is range between and devides parts


#5 sum of list
print(np.sum([1,2,3,4,5,5])) #it is used for fastness of the perform

#6 mean 
print(np.mean([1,2,3,4]))
# 7 median

print(np.median([1,2,3,4,6]))

list1=[1,2,3]
mid=len(list1)//2
print(list1[mid])

#even numbers
list1=[1,2,3,4]
mid=len(list1)//2
print((list1[mid]+list1[mid-1])/2)

#average of 2d
print(np.mean(
    [
        [1,2],
        [3,4]]
        )) #op 2.5

#average of 2d and use axis for vertical individuals
print(np.mean(
    [
        [1,2],
        [3,4]],axis=1
        ))
   #op is [1.5  3.5]

#average of 2d and use axis for vertical individuals
print(np.mean(
    [
        [1,2],
        [3,4],
        [6,9]
    ],axis=1
        ))
   #op is [1.5  3.5]
   #same using as a median also

#mode ---
# repeating value

# using np and operator methods

# 1.shape

mat=np.array([[1,2],[3,4]])
mat2=[[[1,2,3]]]
print(np.shape(mat))#it should be shown 2x2 like
print(np.ndim(mat))#it shows dimensions
print(np.ndim(mat2)) #dimensions showned

#2.reshape
dim1=np.array([1,2,3,4,5,6])#1d array
print(np.reshape(dim1,(2,3))) #in array name and 2 rows and 3 columns showned
print(np.reshape(dim1,(3,2))) #3 rows and 2 colums



# 2.flatten

#---converts n or multidimesional to 1d array
arr=[[1,2,3,4,5,6],[7,8,9,10,11,12],[13,14,15,16,17,18]]
print(len(arr))#length  4 showned only
print(np.array(arr).flatten())




#3. unique
# 4.Concatenate
a=np.array([1,2])
b=np.array([1,2])
print(np.concatenate((a,b),axis=0))

#for 2d concatenation
a=np.array([[1,2],[2,3]])
b=np.array([[1,2],[2,3]])
print(np.concatenate((a,b),axis=1)) #o means individual showned but axis 1 is both 2 or more concatenationes



#5.clip
#6.dot






