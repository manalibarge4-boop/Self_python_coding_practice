#Q1 Create a DataFrame with columns Name, Age, and Marks.
import pandas as pd
data = {
    'Name': ['Aditi', 'Priya', 'Sneha'],
    'Age': [21, 22, 20],
    'Marks': [85, 90, 75]
}
#Q2 Display the complete DataFrame.
df = pd.DataFrame(data)
print(df)

#Q3 Display students who scored more than 80.
result = df[df['Marks'] > 80]
print(result)

#Q4 Add a new column called City.
df['City'] = ['Pune', 'Satara', 'Mumbai']
print(df)

#Q5 Display the first two rows.
print(df.head(2))

