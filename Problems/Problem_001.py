
# Problem 001: Number Analyzer
# Difficulty: Easy
# Concepts: map(), filter(), lambda, def, max(), min(), sum()

def number_analyzer(numbers):

    # Square of all numbers using map()
    squares = list(map(lambda x: x * x, numbers))

    # Even numbers using filter()
    even_numbers = list(filter(lambda x: x % 2 == 0, numbers))

    # Positive, Negative or Zero using lambda
    signs = list(map(
        lambda x: "Positive" if x > 0 else "Negative" if x < 0 else "Zero",
        numbers
    ))

    # Complete report
    report = {
        "Original Numbers": numbers,
        "Squares": squares,
        "Even Numbers": even_numbers,
        "Maximum": max(numbers),
        "Minimum": min(numbers),
        "Sum": sum(numbers),
        "Number Types": signs
    }

    return report


# Taking input
a = list(map(int, input("Enter elements: ").split()))

if len(a) > 0:
    result = number_analyzer(a)

    for key, value in result.items():
        print(key, ":", value)
else:
    print("Please enter at least one number.")
