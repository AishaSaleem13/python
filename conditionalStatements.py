# logical questions and answers

#  Q1 Write a Python program that takes an integer input from the user and prints whether it is even or odd.

# input = int(input("Enter a number:"))
# if  input%2 ==0:
#     print(f"{input }is an even number")
# else:
#     print(f"{input} is  an odd number ") 

#  Q2 Write a Python program that takes a number as input and prints whether it is positive, negative, or zero.
# addition also check even or odd

# input =int(input("Enter a number:"))
# if input >0 and input %2==0:
#     print("positive and its's even")
# elif input>0 and input %2 !=0:
#     print("positive and it's odd")
# elif input ==0:
#     print("it's zero")   
# else:
#     print("negative number")   


# Q3    Write a Python program that takes three numbers as input and prints the largest among them but not use the max function.
# input1 =int(input("Enter first number:"))
# input2 =int(input("Enter second number:"))
# input3 =int(input("Enter third number:"))

# if input1>input2 and input1>input3:
#     print(f"{input1 }is greater than {input2 } and {input3}")
# elif input2>input1 and input2>input3:
#        print(f"{input2 }is greater than {input1 } and {input3}")
# else:
#       print(f"{input3 }is greater than {input1 } and {input2}")
#      second sir way 

#         num1=float(input("Enter First Number"))
# num2=float(input("Enter Second Number"))
# num3=float(input("Enter Third Number"))

# if num1>num2 and num1>num3:
#     largest=num1

# elif num2>num1 and num2>num3:
#     largest=num2

# else:
#     largest=num3

# print("Largest Number is: ",largest)
# Q4 Write a Python program that takes a year as input and checks whether it is a leap year or not. 
# Year =int(input("Enter a year:"))
# if Year%4==0 and Year % 100!=0 and Year%400==0 :
#     print(f"({Year} is a laeap year )")
# else:
#     print(f"{Year} is not a leap year")

# vowels=input("Enter a character:")
# if len(vowels)>1:
#     print("just give single alphabet to check ")
# elif vowels.lower() in ("a","e","i","o","u"):
#     print(f"{vowels} is a vowel")
# else:
#     print(f"{vowels} is a consonant")
    