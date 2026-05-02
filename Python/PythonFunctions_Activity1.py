# Write 2 Python functions to:
# Show the list content
# Find the max value in the list
# Sample List: [10, 2, 3, 4, 7]
# Expected Output:
# The content of the list is: [10, 2, 3, 4, 7]
# The max value in the list: 10

myList = [10, 2, 3, 4, 7] #Create the list for the activity

def ListContent(list): #Create the function to display the list
    print("The content of the list is: ",list)

def MaxValue(list): #Create the function to find the max value of the list
    print("The maximum value in the list is: ",max(list))

ListContent(myList) #Call the function to display the list
MaxValue(myList) #Call the function to find the max value and display it