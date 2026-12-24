"""
Practical Question 1: Create a bar graph

Write a Python program that:
1. Imports Matplotlib.
2. Creates a list of subjects: Python, Java, DBMS, DSA.
3. Creates a list of marks: 85, 75, 90, 80.
4. Displays a bar graph.
5. Adds the title "Student Marks".
6. Adds X-axis label "Subjects".
7. Adds Y-axis label "Marks".
"""
import matplotlib.pyplot as plt
subjects = ['Python', 'Java', 'DBMS', 'DSA']
marks = [85, 75, 90, 80]
plt.bar(subjects, marks)

plt.title("Student Marks")
plt.xlabel("Subjects")
plt.ylabel("Marks")
plt.show()