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
