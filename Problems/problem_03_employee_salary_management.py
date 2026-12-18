employees = ["Aman", "Rohit", "Nitesh", "Priya"]
salaries = [20000, 25000, 35000, 18000]

# zipp = list(zip(employees,salaries))
# print(zipp)

# second = list(filter(lambda x : x[1] > 20000 , zipp))
# print(second)

# third = list(map(lambda x : (x[0] ,x[1] + (x[1]*0.1)) , zipp))
# print(third)

# fourth = list(sorted(third , key = lambda x : x[1] , reverse = True))
# print(fourth)

# def total_bonus(*args):
#     return sum(args)
# result = total_bonus(2000,1000,4000,7000)
# print(result)

employees = ["Aman", "Rohit", "Nitesh", "Priya"]
salaries = [20000, 25000, 35000, 18000]


def salary_report(employees, salaries, *bonuses):

    # 1. Zip employee and salary
    records = list(zip(employees, salaries))

    # 2. Filter salary > 20000
    filtered = list(filter(lambda x: x[1] > 20000, records))

    # 3. Increase salary by 10%
    incremented = list(map(lambda x: (x[0], x[1] * 1.10), filtered))

    # 4. Sort salary in descending order
    result = sorted(incremented, key=lambda x: x[1], reverse=True)

    # 5. Calculate total bonus
    total_bonus = sum(bonuses)

    # 6. Print complete salary report
    print("========== SALARY REPORT ==========")
    print("Employee\tSalary")

    for name, salary in result:
        print(f"{name}\t\t{salary:.0f}")

    print("-----------------------------------")
    print("Total Bonus:", total_bonus)
    print("===================================")


# Function call
salary_report(employees, salaries, 1000, 2000, 500)
