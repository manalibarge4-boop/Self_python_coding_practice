#Sorting
#Sorting means arranging elements in ascending order (smallest to largest).
import numpy as np
arr = np.array([50, 20, 40, 10, 30])
print("Original array:", arr)
print("Sorted array:", np.sort(arr))

#Finding the index – np.where()
#Suppose you want to find the position of a particular value.
import numpy as np
arr = np.array([10, 20, 30, 40, 50])
result = np.where(arr == 30)
print(result)

#Filtering elements
#Suppose you want to display only numbers greater than 25.
import numpy as np
arr = np.array([10, 20, 30, 40, 50])
result = [arr > 25]
print(result)

import numpy as np
arr = np.array([10, 20, 30, 40, 50])
result = arr[arr > 25]
print(result)