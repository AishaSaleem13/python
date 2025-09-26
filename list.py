# List Logical Questions

# 1: Given a list of numbers, write a Python program to find the second-largest number.
# arr=[10,20,4,45,99]
# array=arr.sort(reverse=True)
# print(arr)
# print(arr[1])
# 2:Write a Python program to remove duplicate elements from a list.

# arr=[1, 2, 2, 3, 4, 4, 5]

# array=list(set(arr))
# print(array)

# numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# reversedList=[]
# for i in range(10,0,-1):
#     reversedList.append(i)

# print(reversedList)


numbers = [1, 2, 3, 2, 1]
reversedList=list(reversed(numbers))

if numbers==reversedList:
    print("it is palindrome")
else:
    print("not a palindrome")