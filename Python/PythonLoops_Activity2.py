# Write a Python program to create the multiplication table (from 1 to 10) of a number

# Create a variable for the user's input
num = int(input("Enter a number: "))
i = 1

# Create a loop to multiplicate the input for i
# i value increases each time loops repeat until it reaches 10
while i <= 10:
    print(num," x ",i," =",(num * i))
    i += 1