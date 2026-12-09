
def division(*numbers):

    if len(numbers) < 2:
        raise ValueError("At least two numbers are required.")

    for num in numbers:
        if isinstance(num, bool) or not isinstance(num, (int, float)):
            raise TypeError("All inputs must be numeric.")

    result = numbers[0]

    try:
        for num in numbers[1:]:

            if num == 0:
                raise ZeroDivisionError(
                    "Cannot divide a number by zero."
                )

            result /= num

        return round(result, 2)

    except ZeroDivisionError:
        raise
