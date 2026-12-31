import numpy as np
marks =  np.array([
    [85, 78, 90],
    [92, 88, 85],
    [75, 82, 80],
    [88, 90, 92],
    [70, 76, 72]
])
print("Students marks:")
print(marks)
print("Shape:", marks.shape)
print("Dimensions:", marks.ndim)
print("Average marks:", np.mean(marks))
#Average marks of each students
average = np.mean(marks, axis=1) #axis=1 row wise calculation
                                 #axis=0 column wise calculation 
print("Average marks of each students:")
print(average)