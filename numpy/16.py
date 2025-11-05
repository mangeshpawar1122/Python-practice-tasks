
# 15.	Discuss the difference between np.mean() and np.median() using an example.
import numpy as np
data1 = np.array([1, 2, 3, 4, 5]) 
data2 = np.array([1, 2, 3, 4,100])
print("Mean (data1):", np.mean(data1))      # 3.0
print("Median (data1):", np.median(data1))  # 3.0
print("Mean (data2):", np.mean(data2))      # 22.0
print("Median (data2):", np.median(data2))  # 3.0

