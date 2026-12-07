from unittest import result

a = 10
b = 0

try:

   result = a/b
   print(result)

except ZeroDivisionError:
         print("Division by zero")
#----------------------------------------------
try:
    num = int(input("Enter a number: "))

except ValueError:
    print("Please enter a number")

else:
    print("your number is:", num)

#--------------------------------------------------

try:
    file = open("test.txt", "r")
    print(file.read())

except FileNotFoundError:
        print("File not found")

finally:
    print("Program ended")


