import matplotlib.pyplot as plt

subjects = ['Python', 'Java', 'DBMS', 'DSA']
marks = [85, 75, 90, 80]

# Line Graph
plt.plot(subjects, marks)
plt.title("Line Graph")
plt.xlabel("Subjects")
plt.ylabel("Marks")
plt.show()

# Bar Graph
plt.bar(subjects, marks)
plt.title("Bar Graph")
plt.xlabel("Subjects")
plt.ylabel("Marks")
plt.show()

# Pie Chart
plt.pie(marks, labels=subjects, autopct='%1.1f%%')
plt.title("Pie Chart")
plt.show()

# Histogram
plt.hist(marks, bins=5)
plt.title("Histogram")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.show()