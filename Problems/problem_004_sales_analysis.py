import numpy as np

employees = ["Aman", "Rohit", "Nitesh", "Priya", "Neha"]

sales = np.array([
    [12000, 15000, 18000],
    [10000, 13000, 11000],
    [20000, 22000, 25000],
    [15000, 14000, 16000],
    [18000, 17000, 19000]
])

months = ["Jan", "Feb", "Mar"]

# 1. Total and average sales
total = np.sum(sales, axis=1)
average = np.average(sales, axis=1)

print("Total Sales:", total)
print("Average Sales:", average)

# 2. Overall highest and lowest sales
print("Highest Sale:", np.max(sales))
print("Lowest Sale:", np.min(sales))

# 3. Monthly total sales
print("Monthly Sales:", np.sum(sales, axis=0))

# 4. Highest sales employee
print("Top Employee:", employees[np.argmax(total)])

# 5. Employees with sales above 45000
emp = np.array(employees)
print("Employees above 45000:", emp[total > 45000])

# 6. Statistical analysis
print("Mean:", np.mean(sales))
print("Median:", np.median(sales))
print("Standard Deviation:", np.std(sales))

# 7. Boolean masking
print("Sales above 15000:", sales[sales > 15000])

# 8. Increase sales by 10%
result = sales * 1.1
print("Updated Sales:", result)
