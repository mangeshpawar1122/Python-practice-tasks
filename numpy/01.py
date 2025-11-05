# 1 NumPy Practice Questions
# A. Array Creation & Properties
# 1.	Create a 1D NumPy array with values from 10 to 20.
# 2.	Make a 2D array of shape (3, 4) filled with the number 7.
# 3 check the shape, size, and dimensions of the array created in Q2.
# 4.	Use np.arange() to generate values from 0 to 30 (step 3), then reshape to (2, 5).
# 5.	Create a 4×4 identity matrix.
# 6.	Make a 3×3 array of random values in the range [0, 1).
# 7.	Square each element in the array [2, 4, 6] using NumPy.
# 8.	Convert the Python list [100, 200, 300] to a NumPy array and print its data type.
# 9.	Create a 1D array of 6 evenly spaced numbers from 0 to 5 using np.linspace().
# 10.	What happens if you do np.array([1, 2, 'three'])?

"""
# 1.	Create a 1D NumPy array with values from 10 to 20.
import numpy as np
i=np.arange(10,21)
print(i)


# 2.	Make a 2D array of shape (3, 4) filled with the number 7.
import numpy as np
arr=np.full((3,4),7)
print(arr)


# 3 check the shape, size, and dimensions of the array created in Q2.
print("check the size=",arr.size)
print("check a shape=",arr.shape)


# 4.Use np.arange() to generate values from 0 to 30 (step 3), then reshape to (2, 5).
import numpy as np
arr=np.arange(0,30,3)
arr.reshape(2,5)
print(arr)

# 5.Create a 4×4 identity matrix.
import numpy as np
data=np.identity(4)
print(data)
#step 2
data2=np.eye(4)
print(data2)
#step 3
#import numpy as np
zeros = np.zeros((4, 4))
print(zeros)


# 6.Make a 3×3 array of random values in the range [0, 1).
import numpy as np
rand = np.random.rand(3, 3) 
np.arange(0,1)
print(rand)



# 7.Square each element in the array [2, 4, 6] using NumPy.
import numpy as np
arr=np.array([2, 4, 6] )**2    # this is a dairect
print(arr)

# step 2
#data=np.square(arr)    #this is a step two and using a dairect square function
#print(data)

# step 3
#squr=arr**2           # this is a step three and using a without function 
#print(squr)




# 8.Convert the Python list [100, 200, 300] to a NumPy array and print its data type.
import numpy as np
lst =np.array([100, 200, 300])
print(lst.dtype)




# 9.Create a 1D array of 6 evenly spaced numbers from 0 to 5 using np.linspace().
import numpy as np
arr=np.linspace(0,5,6)
print(arr)


# 10. What happens if you do np.array([1, 2, 'three'])?
import numpy as np
arr=np.array([1, 2, 'three'])
print(arr)
print(arr.dtype)


# B. Statistics & Basic Analysis
# 11.Given [3, 7, 1, 9, 5], compute the mean, maximum, and sum.
import numpy as np
arr=np.array([3, 7, 1, 9, 5])
main=np.mean(arr)
maximam=np.max(arr)
sum_data=np.sum(arr)
print(main)
print(maximam)
print(sum_data)
print(arr)


# 12.For [4, 8, 15, 16, 23, 42], find the mean, median, and standard deviation.
import numpy as np
arr=np.array([4, 8, 15, 16, 23, 42])
main=np.mean(arr)
med=np.median(arr)
div=np.std(arr)
print(arr)
print(main)
print(med)
print(div)


# 13.Compute the product of all elements in [2, 3, 4, 5].
import numpy as np
arr=np.prod([2, 3, 4, 5])
print(arr)

# 14.	What's the variance of [10, 20, 30, 40, 50]?
import numpy as np 
arr=np.var([10, 20, 30, 40, 50])
print(arr)


# 15.	Discuss the difference between np.mean() and np.median() using an example.
import numpy as np
data1 = np.array([1, 2, 3, 4, 5]) 
data2 = np.array([1, 2, 3, 4,100])
print("Mean (data1):", np.mean(data1))      # 3.0
print("Median (data1):", np.median(data1))  # 3.0
print("Mean (data2):", np.mean(data2))      # 22.0
print("Median (data2):", np.median(data2))  # 3.0



# C. Element-wise Arithmetic
# 16.	Given a = [2, 4, 6] and b = [1, 3, 5], perform element-wise addition, subtraction, multiplication, and division.
import numpy as np
a=np.array([2, 4, 6] )
b=np.array([1, 3, 5])
print(a+b)
print(a-b)
print(a*b)
print(a/b)



# 17.	Raise each element of [1, 2, 3, 4] to the power of 2.
import numpy as np
rais=np.array([1, 2, 3, 4])
print(rais)
data=np.power(rais,2)
print(data)

# 18.	Perform floor division between [10, 20, 30] and [3, 5, 7].
import numpy as np
a=np.array([10, 20, 30] )
b=np.array([3, 5, 7])
print(a//b)


# 19.	Apply modulo operation: [10, 15, 20] % [3, 4, 5].
import numpy as np
a=np.array([10, 15, 20])
b=np.array([3, 4, 5])
print(a%b)


# 20.	Add scalar 10 to the array [1, 2, 3] via broadcasting.
import numpy as np
arr=np.array([1, 2, 3])
print(arr)
data=arr + 10
print(data)



# D. Matrix Maths & Shapes
# 21.	Define two 2×2 matrices and compute their dot (matrix) product.
import numpy as np
a=np.array([[1, 2],
              [3, 4]])
b=np.array([[5, 6],
              [7, 8]])
dot_product = np.dot(a, b)
print(dot_product)


# 22.	Transpose the 2D array [[1, 2], [3, 4]].
import numpy as np
arr=np.array([[1, 2], [3, 4]])
data=arr.T
print(data)


# 23.	What’s the shape of the result of multiplying a 2×3 matrix with a 3×2 matrix?
import numpy as np

A = np.array([[1, 2, 3],
              [4, 5, 6]])       # 2×3

B = np.array([[7, 8],
              [9, 10],
              [11, 12]])  
data=A @ B
print(data.shape)


# 24.	Multiply a 3×2 matrix by a 2×1 vector using @.
import numpy as np

A = np.array([[1, 2],
              [3, 4],
              [5, 6]
              ])
B = np.array([[7],
              [8]])
dot_product =A@B  
print(dot_product)

#25.	For a 3×3 matrix, print both its transpose and its element-wise square.

import numpy as np
A = np.array([[1, 2, 3],
              [4, 5, 6],
              [7, 8, 9]])
data=A.T
print(data)
data2=A**2
print(data2)
print(A)

# E. Indexing & Slicing
# 26.	From [10, 20, 30, 40, 50, 60], extract elements from index 2 to 4.
import numpy as np
arr=np.array([10, 20, 30, 40, 50, 60])
print(arr[2:4])

# 27.	Reverse [5, 10, 15, 20] using slicing.
import numpy as np
arr=np.array([5, 10, 15, 20])
print(arr[::-1])


# 28.	From [100, 200, 300, 400, 500], extract every second element.
import numpy as np
arr=np.array([100, 200, 300, 400, 500])
print(arr[2:3])




# 29.	Print the last three elements of [1, 3, 5, 7, 9, 11].
import numpy as np
arr=np.array([1, 3, 5, 7, 9, 11])
print(arr[-3:])


# 30.	From:
# a = np.array([
#  [1, 2, 3],
#  [4, 5, 6],
#  [7, 8, 9]
#])
# extract the center 2×2 submatrix.
import numpy as np
a = np.array([
 [1, 2, 3],
 [4, 5, 6],
 [7, 8, 9]
])
sub = a[0+1:0+3, 0+1:0+3]
print(sub)
"""

# F. Broadcasting
# 31.	Add the vector [10, 20] to each row of the matrix:
# [[1, 2],
# [3, 4],
# [5, 6]]

import numpy as np
arr=np.array([[1, 2],
              [3, 4],
              [5, 6]])
vector=np.array([10, 20])
data=arr + vector
print(data)


# 32.	Multiply every element in a 3×3 matrix by −1.
import numpy as np
matrix = np.array([[1, 2, 3],
                   [4, 5, 6],
                   [7, 8, 9]])
data1=matrix * -1
print(data1)


# 33.	Subtract [1, 2, 3] from each row of a 3×3 matrix using broadcasting.
import numpy as np
matrix = np.array([[5, 6, 7],
                   [8, 9, 10],
                   [11, 12, 13]])
subtract=np.array([1, 2, 3] )
data2=matrix - subtract
print(data2)


# 34.	Explain why np.array([[1,2,3]]) + np.array([[4],[5]]) fails (hint: shapes).
import numpy as np

a = np.array([[1, 2, 3]])  
b = np.array([[4], [5]]) 
data3=a + b
print(data3)


# 35.	Add scalar 5 to all elements of a 4×4 matrix.
import numpy as np
matrix = np.array([[1, 2, 3, 4],
                   [5, 6, 7, 8],
                   [9, 10, 11, 12],
                   [13, 14, 15, 16]])
data4=matrix + 5
print(data4)

# G. Sorting & Argsort
# 36.	Sort the 1D array [15, 3, 9, 8, 25] in ascending order.
import numpy as np
arr=np.array([15, 3, 9, 8, 25])
data5=np.sort(arr)
print(data5)



# 37.	Sort a 3×3 array row-wise (axis=1).
import numpy as np
arr = np.array([[15, 3, 9],
                [8, 25, 1],
                [7, 2, 6]])
data6=np.sort(arr,axis=1)
print(data6)


# 38.	Sort a 3×3 array column-wise (axis=0).
import numpy as np
arr = np.array([[15, 3, 9],
                [8, 25, 1],
                [7, 2, 6]])
data6=np.sort(arr,axis=0)
print(data6)


# 39.	What does np.argsort([10, 5, 8, 1]) return?
import numpy as np
arr=np.argsort([10, 5, 8, 1])
print(arr)

# 40.	Apply an in-place row-wise sort on:
# [[9, 4, 7],
# [1, 3, 2]]
import numpy as np
arr = np.array([[9, 4, 7],
                [1, 3, 2]])
data7=np.sort(arr,axis=1)
print(arr)



# H. Conditional Indexing & Masking
# 41.	From [4, 10, 12, 3, 7], find all elements greater than 7.
import numpy as np

arr = np.array([4, 10, 12, 3, 7])
result=arr [arr > 7]
print(result)

# 42.	Replace even numbers in [1, 2, 3, 4, 5] with 0.
import numpy as np

arr = np.array([1, 2, 3, 4, 5])
arr[arr%2==0]=0
print(arr)


# 43.	Given x = [10, 20, 30, 40], select elements less than 25.
import numpy as np

x = np.array([10, 20, 30, 40])
a=x[x<25]
print(a)


# 44.	Count how many numbers in [10, 15, 20, 25, 30] are divisible by 10.
import numpy as np
num=np.array([10, 15, 20, 25, 30])
data=np.sum(num%10==0)
print(data)

# 45.	With a threshold of 50, cap all values in an array to be at most 50.
import numpy as np

arr = np.array([20, 55, 45, 80, 10])
data=np.clip(arr,None,50)
print(data)


# I. Advanced 2D & 3D Handling
# 46.	Extract the first column of a 4×3 array.
import numpy as np
arr = np.array([[1, 2, 3],
                [4, 5, 6],
                [7, 8, 9],
                [10, 11, 12]])
data=arr[:,0]
print(data)


# 47.	From [[1, 2], [3, 4], [5, 6]], extract its last row.
import numpy as np

arr = np.array([[1, 2],
                [3, 4],
                [5, 6]])
data=arr[-1]
print(data)

# 48.	From:
#[[10, 20, 30],
# [40, 50, 60],
# [70, 80, 90]]
#extract the submatrix:
# [[50, 60],
# [80, 90]]

import numpy as np
arr = np.array([[10, 20, 30],
                [40, 50, 60],
                [70, 80, 90]])
sub = arr[1:, 1:]

print(sub)

# 49.	Retrieve the main diagonal of a square matrix using np.diag().
import numpy as np
matrix = np.array([[1, 2, 3],
                   [4, 5, 6],
                   [7, 8, 9]])
diag = np.diag(matrix)

print(diag)


# 50.	Reshape a 1D array of 24 elements into a 3D array shaped (2, 3, 4).
import numpy as np
arr = np.arange(24)
reshp=arr.reshape(2,3,4)
print(reshp)