"""
Question: Write a Python program to:
1. Create a NumPy array containing 10, 20, 30, 40, 50.
2. Display the array.
3. Find its sum and average.
4. Find the maximum and minimum values.
5. Sort the array.
6. Display elements greater than 25.
7. Display the shape and dimensions.
"""
import numpy as np
arr = np.array([10, 20, 30, 40, 50])
print(arr)
print("Sum:", np.sum(arr))
print("Average:", np.mean(arr))
print("Maximum:", np.max(arr))
print("Minimum:", np.min(arr))
print("Sorted array:", np.sort(arr))
print("Element greater than 25:", arr[arr > 25])
print("Shape:", np.shape(arr))
print("Dimensions:", np.ndim(arr))