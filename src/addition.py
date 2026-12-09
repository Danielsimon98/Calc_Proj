
def addition(*numbers):

    if not numbers:
        raise ValueError("At least one number is required.")

    for num in numbers:
        if isinstance(num, bool) or not isinstance(num, (int, float)):
            raise TypeError("All inputs must be numeric.")

    total = 0

    for num in numbers:
        total += num

    result = round(total, 2)

    return result
