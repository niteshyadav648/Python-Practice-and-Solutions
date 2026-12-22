
import pandas as pd

# Problem 004: Pandas Fundamentals

# Creating a DataFrame
data = {
    "Name": ["Rahul", "Aman", "Priya", "Neha", "Rohit"],
    "Age": [22, 24, 23, 25, 21],
    "Marks": [85, 90, 78, 95, 88],
    "City": ["Jaipur", "Delhi", "Jaipur", "Gurgaon", "Delhi"]
}

df = pd.DataFrame(data)

# 1. Print DataFrame
print("Complete DataFrame:")
print(df)

# 2. Total rows and columns
print("\nShape:")
print(df.shape)

# 3. Select Name column
print("\nName Column:")
print(df["Name"])

# 4. Select multiple columns
print("\nName and Marks:")
print(df[["Name", "Marks"]])

# 5. Select third student's record
print("\nThird Student:")
print(df.iloc[2])

# 6. Fourth student's marks
print("\nFourth Student Marks:")
print(df.iloc[3]["Marks"])

# 7. First three rows
print("\nFirst Three Rows:")
print(df.iloc[:3])

# 8. Last two rows
print("\nLast Two Rows:")
print(df.iloc[-2:])

# 9. Column data types
print("\nData Types:")
print(df.dtypes)

# 10. Average marks
print("\nAverage Marks:")
print(df["Marks"].mean())
