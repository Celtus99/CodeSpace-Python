#Write a Python function that takes a number as a parameter and check the number is a prime or not.
#Note: Prime numbers are the numbers that are only divisible by themselves and 1,
#in other words, if we try to divide them by another number, the result is not a whole number
#So, if we divide the number by anything other than 1 or itself, we will get a remainder that is not zero.
#Negative numbers can not be prime.

n = int(input("Enter a number: ")) #Create a value to store user's input
IsPrime = True  #Set a value to check if the number is prime

for i in range(2, n): #Create a for loop with range from 2 to n
    if n % i == 0: #Check every iteration to see if any number gives remainder 0
        IsPrime = False #If above condition occurs, set IsPrime to False
        print("Is not prime") #Display "Is not prime" as a result
        break #Stop the loop

if IsPrime == True: #Create an if statement to check the IsPrime value
    print("Is prime") #If True, it will display the other result (that the number is prime)

def primefunction(n):
    IsPrime = True
    for i in range(2,n):
        if n % i == 0:
            IsPrime = False
            print("Is not prime")
            break
    if IsPrime == True:
        print("Is prime")

def isprime(n):
    IsPrime = True
    NotValid = "This number is not compatible, please write another one"
    if n < 2:
        IsPrime = False
        print(NotValid)
        return NotValid
    for value in range(2,n):
        if n % value == 0:
            IsPrime = False
            print("It is not prime")
            break

    if IsPrime == True:
        print("It is prime")

isprime(9) #Call the function