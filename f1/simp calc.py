"""A simple calculator for two numbers."""

first = float(input("Enter the first number: "))
operator = input("Enter an operator (+, -, *, /): ").strip()
second = float(input("Enter the second number: "))

if operator == "+":
	result = first + second
elif operator == "-":
	result = first - second
elif operator == "*":
	result = first * second
elif operator == "/":
	if second == 0:
		print("Cannot divide by zero.")
		raise SystemExit
	result = first / second
else:
	print("Invalid operator.")
	raise SystemExit

print("Result:", result)
