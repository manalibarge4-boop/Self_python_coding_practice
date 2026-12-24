#np.zeros()
#Creates an array filled with zeros
#so, we use np.zeros() when we want to create an array with an initial value of zeros.
import numpy as np
arr = np.array(5)
print(arr)

#Example
#have to create a program to store the marks of 5 students
#initially you dont have their marks, you can create an array containing five zeros

import numpy as np
marks = np.zeros(5)
marks[0] = 75
marks[1] = 80
marks[2] = 65
marks[3] = 90
marks[4] = 85

print(marks)

#np.ones()
#Creates an array filled with ones, every elements is initially 1
#Syntax: np.ones(mumber_of_elements)

import numpy as np
arr = np.ones(4)

print(arr)
#imagine you want to create an array representing five students who have initially passed a test.
#you can initialize all five values to 1(where 1 represents passed).
import numpy as np
result = np.ones(5)
print(result)

#np.arrange()
#creates a sequence of numbers
import numpy as np
arr = np.arange(1, 10)
print(arr)

#np.reshape()
#Changes the shape of array
import numpy as np
arr = np.array([10, 20, 30, 40, 50, 60])
new_arr = arr.reshape(2, 3)
print(new_arr)

#Program
import numpy as np

arr = np.array([50, 20, 40, 10, 30, 60])

print("Original Array:", arr)

print("Sum:", np.sum(arr))

print("Mean:", np.mean(arr))

print("Maximum:", np.max(arr))

print("Minimum:", np.min(arr))

print("Sorted Array:", np.sort(arr))

print("Reshaped Array:")
print(arr.reshape(2, 3))