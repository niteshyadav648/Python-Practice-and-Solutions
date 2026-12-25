```python
import pandas as pd

employees = pd.DataFrame({
    "Emp_ID": [101, 102, 103, 104, 105, 106],
    "Name": ["Rahul", "Aman", "Priya", "Neha", "Rohit", "Karan"],
    "Department": ["IT", "HR", "IT", "HR", "Sales", "IT"],
    "Salary": [30000, 25000, 40000, 35000, 28000, 45000],
    "Age": [23, 25, 24, 26, 22, 27],
    "Attendance": [90, 85, 95, 80, 75, 92]
})

bonus = pd.DataFrame({
    "Emp_ID": [101, 102, 103, 105, 107],
    "Bonus": [3000, 2000, 5000, 2500, 4000]
})

department = pd.DataFrame({
    "Department": ["IT", "HR", "Sales"],
    "Manager": ["Amit", "Suman", "Raj"]
})

# 1. GroupBy — Department-wise total Salary calculate karo.
print(employees.groupby("Department")["Salary"].sum())
print("-------Next-------")

# 2. GroupBy — Department-wise average Salary calculate karo.
print(employees.groupby("Department")["Salary"].mean())
print("-------Next-------")

# 3. GroupBy — Har Department mein employees count karo.
print(employees.groupby("Department")["Name"].count())
print("-------Next-------")

# 4. Aggregation — Ek hi agg() mein Salary ka sum, mean, max aur min nikalo.
print(employees["Salary"].agg(["sum", "mean", "max", "min"]))
print("-------Next-------")

# 5. Named Aggregation — Department-wise Total, Average aur Highest Salary nikalo.
print(employees.groupby("Department").agg(
    Total_Salary=("Salary", "sum"),
    Average_Salary=("Salary", "mean"),
    Highest_Salary=("Salary", "max")
))
print("-------Next-------")

# 6. Merge — employees aur bonus ko Emp_ID ke basis par inner merge karo.
print(pd.merge(employees, bonus, on="Emp_ID", how="inner"))
print("-------Next-------")

# 7. Merge — employees aur bonus ka left merge karo.
print(pd.merge(employees, bonus, on="Emp_ID", how="left"))
print("-------Next-------")

# 8. Join — Emp_ID ko index banakar employees aur bonus ko inner join karo.
print(
    employees.set_index("Emp_ID").join(
        bonus.set_index("Emp_ID"),
        how="inner"
    )
)
print("-------Next-------")

# 9. Concat — Do employee DataFrames ko row-wise concat karo.
print(pd.concat([employees, employees], axis=0, ignore_index=True))
print("-------Next-------")

# 10. Map — Department ke naam ko uppercase mein convert karo.
employees["Department"] = employees["Department"].map(
    lambda x: x.upper()
)
print(employees["Department"])
print("-------Next-------")

# 11. Apply — Salary mein 10% increment calculate karke new column banao.
employees["Incremented_Salary"] = employees["Salary"].apply(
    lambda x: x * 1.10
)
print(employees[["Name", "Salary", "Incremented_Salary"]])
print("-------Next-------")

# 12. Apply axis=1 — Salary aur Attendance ke basis par Performance banao.
# Salary >= 35000 AND Attendance >= 90 -> Excellent
# Otherwise -> Normal

def check_performance(row):
    if row["Salary"] >= 35000 and row["Attendance"] >= 90:
        return "Excellent"
    else:
        return "Normal"

employees["Performance"] = employees.apply(
    check_performance, axis=1
)

print(employees[["Name", "Salary", "Attendance", "Performance"]])
```
