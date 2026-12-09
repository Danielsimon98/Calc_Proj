******* README FILE ********
________________________________


Objective:
---------------------------------------

1) We are trying to build a calculator with basic of 4 operations, Addition, Subtraction, Multiplication, Division.
2) It should accept more inpputs to if given not limited to 2 inputs only.
3) Should create 4 different function for each operation, and a main.py for combining the 4 operations to produce the result.
4) It includes input validation, exception handling, variable-length arguments, and result formatting


Project Structure:
----------------------------------------

Advanced_Calculator/
│
├── src/
│   ├── addition.py
│   ├── subtraction.py
│   ├── multiplication.py
│   ├── division.py
│   └── main.py
│
└── README.md


Requirements:
------------------------------------------

- Python 3.10 or later recommended.
- Visual Studio Code.
- Python extension for VS Code.


Technonogies Used:
------------------------------------------

- Python 3
- Visual Studio Code
- Python Functions
- Modules and Imports
- Exception Handling
- Variable-Length Arguments (*args)


Features:
--------------------------------------------

- Addition: Adds multiple numbers using variable-length arguments.
- Subtraction: Subtracts multiple numbers sequentially.
- Multiplication: Multiplies multiple numbers and identifies zero values.
- Division: Divides numbers sequentially with zero-division protection.
- Input Validation: Checks whether the entered values are numeric.
- Exception Handling: Handles invalid inputs and mathematical errors.
- Modular Programming: Each mathematical operation is implemented in a separate Python file.
- Result Formatting: Displays results rounded to two decimal places.

Steps to Run the Project:
----------------------------------------------

**Step 1: Open the Project in VS Code**

Open Visual Studio Code and select:
File → Open Folder → Calc_Proj

**Step 2: Open the Terminal**

Use the shortcut:
Ctrl + ` , Or select Terminal → New Terminal.

**Step 3: Navigate to the src Folder**

- Bash -> cd src

**Step 4: Execute the Main.py**

- Bash -> python main.py


**Mathematical Operations**
--------------------------------------------------

*Operation*	                 *Calculation*	           *Result*

Addition	                 100 + 20 + 5	           125
Subtraction	                 100 - 20 - 5	           75
Multiplication	             100 × 20 × 5	           10000
Division	                 100 ÷ 20 ÷ 5	           1


**Error Handling**
----------------------------------------------------

1. ValueError: Handles invalid input counts and numeric conversions.
2. TypeError: Handles non-numeric values passed to mathematical functions.
3. ZeroDivisionError: Prevents division by zero.
4. Unexpected Exceptions: Handles other unforeseen runtime errors.


**Concepts Implemented**
-----------------------------------------------------

- Functions and function calls.
- *args (variable-length arguments).
- Python modules and imports.
- For loops and conditional statements.
- Try-except blocks.
- Input validation.
- Main function execution using if __name__ == "__main__":.