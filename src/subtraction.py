
def subtraction(*numbers):

    if len(numbers) < 2:
        raise ValueError("At least two numbers are required.")

    for num in numbers:
        if isinstance(num, bool) or not isinstance(num, (int, float)):
            raise TypeError("All inputs must be numeric.")

    result = numbers[0]

    for num in numbers[1:]:
        result -= num

    return round(result, 2)
