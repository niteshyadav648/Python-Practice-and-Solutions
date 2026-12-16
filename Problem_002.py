
# Problem 002: Student Result System
# Difficulty: Medium
# Concepts: zip(), filter(), map(), lambda, def, **kwargs

names = ["Aman", "Rohit", "Nitesh", "Priya", "Karan"]
marks = [78, 45, 95, 65, 35]

# 1. Combine names and marks using zip()
result = list(zip(names, marks))
print("Student Results:", result)

# 2. Select passed students using filter()
passed = list(filter(lambda x: x[1] >= 40, result))
print("Passed Students:", passed)

# 3. Add 5 bonus marks using map()
bonus = list(map(lambda x: (x[0], x[1] + 5), result))
print("Bonus Marks:", bonus)

# 4. Identify topper using lambda
topper = list(
    map(
        lambda x: x[0],
        filter(lambda x: x[1] == max(marks), result)
    )
)
print("Topper:", topper)

# 5. Calculate average using def
def calculate_average(marks):
    return sum(marks) / len(marks)

print("Average Marks:", calculate_average(marks))

# 6. Accept additional details using **kwargs
def additional_info(name, mark, **kwargs):
    print("Name:", name)
    print("Marks:", mark)
    print("Additional Details:", kwargs)

additional_info(
    names[0],
    marks[0],
    age=19,
    city="Jaipur",
    branch="AI DS"
)
