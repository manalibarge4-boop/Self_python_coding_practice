#Pie Chart
#A pie chart represents data in the form of slices of a circle.
#For example, marks distribution across subjects (as proportions).
import matplotlib.pyplot as plt
subjects = ['Python', 'Java', 'DBMS', 'DSA']
marks = [85, 75, 90, 80]
plt.pie(marks, labels= subjects, autopct= '%1.1f%%')
plt.title("Subjects Marks Distribution")
plt.show()