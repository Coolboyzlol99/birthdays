#Starting print
print("Hi! This program takes 5 inputs from the user and prints them out when you say a number like 1 represnting birthday 1.")

#Birthday 1
b1 = input("Enter the 1st birthday (DD/MM/YYYY): ")
#Birthday 2
b2 = input("Enter the 2nd birthday (DD/MM/YYYY): ")
#Birthday 3
b3 = input("Enter the 3rd birthday (DD/MM/YYYY): ")
#Birthday 4
b4 = input("Enter the 4th birthday (DD/MM/YYYY): ")
#Birthday 5
b5 = input("Enter the 5th birthday (DD/MM/YYYY): ")
#Enter a number
bdaylist = int(input("Enter a number from 1 to 5 to see the birthday: "))

#Print the birthday
if bdaylist == 1:
    print("The 1st birthday is: " + b1)

if bdaylist == 2:
    print("The 2nd birthday is: " + b2)

if bdaylist == 3:
    print("The 3rd birthday is: " + b3)

if bdaylist == 4:
    print("The 4th birthday is: " + b4)

if bdaylist == 5:
    print("The 5th birthday is: " + b5)
