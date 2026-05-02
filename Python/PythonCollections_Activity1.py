# Write a Python program to sum values of a list
# Sample List: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# Expected Output: The sum is 55

myList = [1,2,3,4,5,6,7,8,9,10] # Create the List for the activity
print("Sample List: ",myList)

# First option to solve this problem would be using the function sum directly

TotalSum = sum(myList) #Create a value to store the total sum
print("(1st option) Total sum is: ",TotalSum) #Print that value

# Second option to solve this problem would be using the function sum and a for loop

ResultSum = sum(i for i in myList) #Create a value to store the total and specify the for loop
print("(2nd option) Total sum is: ",ResultSum) #Print the above value

#Third option to solve this problem would be using a for loop

Total = 0 #Set a value to store the result
for value in myList: #Create a for loop to check every value inside the Collection
    Total += value #Add the different values on the Collection to the result

print("(3rd Option) Total sum is: ",Total) #Print final result from the above loop
