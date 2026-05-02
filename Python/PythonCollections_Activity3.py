# Write a Python program to find the maximum and minimum value of a list
# Sample List: [25, 14, 56, 15, 36, 56, 77, 18, 29, 49]
# Expected Output:
# Original List: [25, 14, 56, 15, 36, 56, 77, 18, 29, 49]
# Maximum value for the above list = 77
# Minimum value for the above list = 14

myList = [25, 14, 56, 15, 36, 56, 77, 18, 29, 49] #Create the list for the activity

# First method to get the desired result (sorting the list)
SortedList = sorted(myList) #Sort the list so the maximum value is the last and the minimum is the first

Maximum = SortedList[-1] #Set the value to store the min value of the list
Minimum = SortedList[0] #Set the value to store the min value of the list

#Print the results as indicated previously
print("Original List: ",myList)
print("Maximum value for the above list = ",Maximum)
print("Minimum value for the above list = ",Minimum)

# Second method to get the desired result (using max and min functions)

MaxValue = max(myList) #Set a value to store the max value of the list
MinValue = min(myList) #Set a value to store the min value of the list

#Print the results as indicated previously
print("Original List: ",myList)
print("Maximum value for the above list = ",MaxValue)
print("Minimum value for the above list = ",MinValue)

#Third method to get those values

MyList = [25, 14, 56, 15, 36, 56, 77, 18, 29, 49]
print("Original List: ",MyList)
MyList.sort()
ValueMax = MyList[-1]
ValueMin = MyList[0]
print(ValueMax)
print(ValueMin)