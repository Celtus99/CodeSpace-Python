# Write a Python program that accepts three numbers and prints
# "All numbers are equal" if all three numbers are equal,
# "All numbers are different" if all three numbers are different
# and  "Neither all are equal or different" otherwise.

# Create variables for each input
num1 = int(input("Enter your first number: "))
num2 = int(input("Enter your second number: "))
num3 = int(input("Enter your third number: "))

# Create an if statement to compare all the variables
if num1 == num2 and num2 == num3:
    print("All numbers are equal")
elif num1 != num2 and num2 != num3 and num1 != num3:
    print("All numbers are different")
else:
    print("Neither all are equal or different")