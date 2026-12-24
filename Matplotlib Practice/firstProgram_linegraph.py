#create a simple line graph showing marks scored by a student.
import matplotlib.pyplot as plt
subjects = ['Python', 'Java', 'DBMS', 'DSA']
marks = [85, 75, 90, 80]
plt.plot(subjects, marks)
plt.title("Students Marks")
plt.xlabel("Subjects")
plt.ylabel("Marks")
plt.show()