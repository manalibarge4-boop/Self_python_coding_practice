import pandas as pd
data = {
    'Name': ['Aditi', 'Priya', 'Sneha'],
    'Age': [21, 22, 20],
    'Marks': [85, 90, 75]
}
df = pd.DataFrame(data)
print(df)

#Important DataFrame functions
import pandas as pd
data = {
    'Name': ['Aditi', 'Priya', 'Sneha', 'Kavya', 'Riya'],
    'Age': [21, 22, 20, 23, 21],
    'Marks': [85, 90, 75, 95, 80]
}
df = pd.DataFrame(data)
print("Student Data:")
print(df)

print("\nFirst five rows: ")
print(df.head())

print("\nLast five rows:")
print(df.tail())

print("\nInformation about dataframe")
print(df.info())

print("\nStatistical Summary:")
print(df.describe())

print("\nShape:")
print(df.shape)

print("\nAll columns name:")
print(df.columns)