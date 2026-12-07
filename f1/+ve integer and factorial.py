def factorial(n):
	if n < 0:
		raise ValueError("Factorial is not defined for negative numbers")
	if n <= 1:
		return 1
	return n * factorial(n - 1)


n = int(input("Enter a non-negative integer: "))

if n > 0:
    print("the factorial of ",n,"is : ",factorial(n))

else:
    print("invalid input")