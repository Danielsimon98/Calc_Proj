
from addition import addition
from subtraction import subtraction
from multiplication import multiplication
from division import division


def main():

    print("=" * 50)
    print("          ADVANCED PYTHON CALCULATOR")
    print("=" * 50)

    try:

        count = int(input("How many numbers do you want to enter? "))

        if count < 2:
            raise ValueError("Please enter at least two numbers.")

        numbers = []

        for i in range(count):

            value = float(
                input(f"Enter number {i + 1}: ")
            )

            numbers.append(value)

        print("\n" + "-" * 50)
        print("              CALCULATION RESULTS")
        print("-" * 50)

        # Addition
        add_result = addition(*numbers)
        print(f"Addition       : {add_result}")

        # Subtraction
        sub_result = subtraction(*numbers)
        print(f"Subtraction    : {sub_result}")

        # Multiplication
        mul_result = multiplication(*numbers)
        print(f"Multiplication : {mul_result}")

        # Division
        try:
            div_result = division(*numbers)
            print(f"Division       : {div_result}")

        except ZeroDivisionError as error:
            print(f"Division       : Error - {error}")

        print("-" * 50)
        print("Calculation completed successfully.")

    except ValueError as error:
        print(f"Input Error: {error}")

    except TypeError as error:
        print(f"Type Error: {error}")

    except Exception as error:
        print(f"Unexpected Error: {error}")


if __name__ == "__main__":
    main()
