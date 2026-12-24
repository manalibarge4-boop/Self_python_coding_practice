#Bar Graph
#A bar graph is used to compare values between different categories.
#For example, marks in different subjects.

import matplotlib.pyplot as plt
subjects = ['Pthon', 'Java', 'DBMS', 'DSA']
marks = [85, 75, 90, 80]
plt.bar(subjects, marks)
plt.title("Student Marks")
plt.xlabel("Subjects")
plt.ylabel("Marks")
plt.show()
