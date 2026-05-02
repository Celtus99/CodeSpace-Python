# Write a Python program to get the Fibonacci series between 0 to 50
# Note: The Fibonacci Sequence is the series of numbers: 0, 1, 1, 2, 3, 5, 8, 13, 21, ...
# Every next number is found by adding up the two numbers before it

a, b = 0, 1 # Create two initial variables for the Fibonacci series
c = 0 # Create an additional variable to store the sum of the two previous values

# Print the two initial values to keep record of them as they will be changing
print(a)
print(b)

# Create a while loop which will stop when a + b is greater than 50
while (a + b) <= 50:
    c = a + b
    print(c)
    a = b
    b = c

# This way each loop we will get the value of c, and a and b will be changing values to keep the series