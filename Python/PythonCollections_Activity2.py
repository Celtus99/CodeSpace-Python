# Write a program to calculate the average value of a list elements
# Sample List: [20, 30, 25, 35, -16, 60, -100]
# Expected Output: Average value of the list elements is 7.7

myList = [20, 30, 25, 35, -16, 60, -100] #Create the list for the Activity

average = sum(myList) / len(myList) #Create a value to store the average
print("Average value of the list elements is: ",average) #Print the above value

#If we want to limit the amount of decimals obtained of the average, we can use the following

FinalResult = f'{average: .1f}' #Create the value to store the average with less decimals
#The ".1f" indicates the number of decimals we want to display
#In this case, we only want one decimal to display, so we write .1f
print("(Less decimals)Average value of the list elements is: ",FinalResult) #Print the above value