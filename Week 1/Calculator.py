import operator
operations = {
    "+": operator.add,
    "-": operator.sub,
    "*": operator.mul,
    "/": operator.truediv,
    "%": operator.mod
}
while True:
    try:
        num1 = float(input("Enter first number: "))
    except ValueError:
        print("Error: Invalid number. Please enter numeric digits only.")
        continue
    action = input("Choose action (+, -, *, /,%) or type 'q' to quit: ").strip()
    if action.lower() == 'q':
        print("Goodbye!")
        break
    if action not in operations:
        print("Error: Unknown operator. Please use +, -, *, /, or %.")
        continue
    try:
        num2 = float(input("Enter second number: "))
    except ValueError:
        print("Error: Invalid number. Starting over.")
        continue
    calc_func = operations[action] #Alias
    try:
        result = calc_func(num1, num2)
        print("Ans: ",result)
    except ZeroDivisionError:
        print("Error: Division by zero is not allowed.")
