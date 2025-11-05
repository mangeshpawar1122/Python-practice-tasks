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
