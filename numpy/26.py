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
