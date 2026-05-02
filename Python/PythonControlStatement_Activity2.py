# Write a Python program that accepts three numbers from the user and print
# "Increasing order" if the numbers are in the increasing order,
# "Decreasing order" if the numbers are in the decreasing order,
# and "Neither increasing or decreasing order" otherwise

# Create variables for each input
num1 = int(input("Enter your first number: "))
num2 = int(input("Enter your second number: "))
num3 = int(input("Enter your third number: "))

# Create an if statement to compare all the variables and check the order
if num1 < num2 and num2 < num3:
    print("Increasing order")
elif num1 > num2 and num2 > num3:
    print("Decreasing order")
else:
    print("Neither increasing nor decreasing order")