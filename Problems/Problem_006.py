"""
Problem 005: Pandas Data Selection & Data Cleaning
Author: Nitesh

Topics Covered:
1. Type Conversion
2. Duplicate Detection & Removal
3. Conditional Filtering
4. AND, OR, NOT Operators
5. Sorting
6. Multi-column Sorting
7. loc and iloc
"""

import pandas as pd

# Dataset
data = {
    "Name": ["Rahul", "Aman", "Priya", "Neha", "Rohit", "Aman", "Karan"],
    "Age": ["22", "24", "23", "25", "21", "24", "26"],
    "Marks": [85, 90, 78, 95, 88, 90, 82],
    "Salary": ["25000", "30000", "28000", "35000", "22000", "30000", "32000"],
    "City": ["Jaipur", "Delhi", "Jaipur", "Gurgaon", "Delhi", "Delhi", "Jaipur"]
}

df = pd.DataFrame(data)

print("\n========== ORIGINAL DATASET ==========")
print(df)


# 1. Type Conversion
df["Age"] = pd.to_numeric(df["Age"])
df["Salary"] = pd.to_numeric(df["Salary"])

print("\n========== DATA TYPES ==========")
print(df.dtypes)


# 2. Duplicate Detection & Removal
print("\n========== DUPLICATE ROWS ==========")
print(df.duplicated())
print("Total Duplicates:", df.duplicated().sum())

df.drop_duplicates(inplace=True)

print("\n========== AFTER REMOVING DUPLICATES ==========")
print(df)


# 3. Age Greater Than 23
print("\n========== AGE > 23 ==========")
df_filtered = df[df["Age"] > 23]
print(df_filtered)


# 4. Marks > 85 AND Age > 22
print("\n========== MARKS > 85 AND AGE > 22 ==========")
df_filtered = df[(df["Marks"] > 85) & (df["Age"] > 22)]
print(df_filtered)


# 5. Students from Jaipur OR Delhi
print("\n========== JAIPUR OR DELHI ==========")
df_filtered = df[(df["City"] == "Jaipur") | (df["City"] == "Delhi")]
print(df_filtered)


# 6. Exclude Students with Marks < 80 using NOT
print("\n========== MARKS >= 80 ==========")
df_filtered = df[~(df["Marks"] < 80)]
print(df_filtered)


# 7. Sort by Marks in Descending Order
print("\n========== MARKS DESCENDING ==========")
df_sorted = df.sort_values(by="Marks", ascending=False)
print(df_sorted)


# 8. Multi-column Sorting
# Age Ascending, Marks Descending
print("\n========== AGE ASCENDING & MARKS DESCENDING ==========")
df_sorted = df.sort_values(
    by=["Age", "Marks"],
    ascending=[True, False]
)
print(df_sorted)


# 9. loc - Select Name and Marks where Age > 22
print("\n========== LOC SELECTION ==========")
df_selected = df.loc[df["Age"] > 22, ["Name", "Marks"]]
print(df_selected)


# 10. iloc - Last 3 Rows and First 3 Columns
print("\n========== ILOC SELECTION ==========")
df_selected = df.iloc[-3:, :3]
print(df_selected)


# 11. Sort Original DataFrame using inplace=True
print("\n========== ORIGINAL DATAFRAME AFTER INPLACE SORTING ==========")
df.sort_values(by="Marks", ascending=False, inplace=True)
print(df)
