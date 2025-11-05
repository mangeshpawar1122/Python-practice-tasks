
# 23.	What’s the shape of the result of multiplying a 2×3 matrix with a 3×2 matrix?
import numpy as np

A = np.array([[1, 2, 3],
              [4, 5, 6]])       # 2×3

B = np.array([[7, 8],
              [9, 10],
              [11, 12]])  
data=A @ B
print(data.shape)
