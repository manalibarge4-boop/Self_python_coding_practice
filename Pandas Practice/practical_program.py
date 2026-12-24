import pandas as pd
data = {
    'Name': ['Aditi', 'Priya', 'Sneha', 'Kavya'],
    'Age': [21, 22, 20, 23],
    'Marks': [85, 90, 75, 95]
}

df = pd.DataFrame(data)
print("Original DataFrame:")
print(df)

print("\nName Column:")
print(df['Name'])

print("\nStudents scoring above 80:")
print(df[df['Marks'] > 80])

print("\nSelecting first row:")
print(df.iloc[0])

df['City'] = ['Pune', 'Satara', 'Mumbai', 'Nashik']

print("\nAfter adding City:")
print(df)

df = df.drop('Age', axis=1)

print("\nAfter deleting Age:")
print(df)