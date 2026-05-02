# Write a Python function to calculate the factorial of a number (a non-negative integer n)
# The function accepts the number as an argument
# Note: The factorial of a number is the product of all the integers from 1 to that number and it is represented by n!
# For example, the factorial of 6! is 1*2*3*4*5*6 = 720
# The factorial is not defined for negative numbers, and the factorial of zero is one, 0! = 1

def factorial(n): #We create the function to calculate the factorial
    FactNum =  1 #Create and set the value which will contain the result as 1
    for num in range(2, n + 1): #Create a for loop and add the range from 2 to the number to enter
        FactNum *= num
    print(FactNum) #Print the result

factorial(6) #Call the function with the desired value

# You can also add an input for the user to choose the number to get the factorial

N = int(input("Enter a number: ")) #Set the value of the number to get the factorial
def Factorial(n):
    factnum = 1
    for value in range(2, N + 1):
        factnum *= value
    print(factnum)

Factorial(N) #Call the function with the number found at the user's input

