#Selecting Columns  from a DataFrame
import pandas as pd
data = {
    'Name': ['Aditi', 'Priya', 'Sneha', 'Kavya'],
    'Age': [21, 22, 20, 23],
    'Marks': [85, 90, 75, 95]
}
df = pd.DataFrame(data)
print(df)

#We want to display only the Name column.
print(df['Name'])
print(df['Age'])
print(df['Marks'])

#Selecting multiple columns
print(df[['Name', 'Marks']])
print(df[['Name', 'Marks', 'Age']])

#Selecting rows using loc and iloc
#loc selects rows using their index labels.
print(df.loc[0])
print(df.loc[2])

#iloc selects rows using their integer positions.
print(df.iloc[1])

#Selecting a particular value
print(df.loc[1, 'Name'])
print(df.loc[3, 'Name'])
print(df.loc[2, 'Age'])

#Filtering DataFrame records
#Suppose we want to display students who scored more than 80 marks.
result = df[df['Marks'] > 80]
print("Students who scored above 80:", result)
#displaying only name 
result = df[df['Marks'] > 80]['Name']
print("Students who scored above 80:", result)

#Adding a new column
#Suppose we want to add a City column.
df['City'] = ['Pune', 'Satara', 'Mumbai', 'Nashik']
print(df)

#Deleting a column
#Suppose we want to delete the Age column.
df = df.drop('Age', axis = 1)
print(df)

