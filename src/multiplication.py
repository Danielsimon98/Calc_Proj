
def multiplication(*numbers):

    if not numbers:
        raise ValueError("At least one number is required.")

    for num in numbers:
        if isinstance(num, bool) or not isinstance(num, (int, float)):
            raise TypeError("All inputs must be numeric.")

    result = 1

    for num in numbers:
        result *= num

    if 0 in numbers:
        print("Notice: Multiplication contains zero.")

    return round(result, 2)
