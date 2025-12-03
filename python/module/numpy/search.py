import numpy as np

arr = np.array([1,2,3,4,5])

x = np.searchsorted(arr, 7)

print(x)