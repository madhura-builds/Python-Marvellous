# 4.Write a program which contains filter(), map() and reduce() in it. 
# Python application which contains one list of numbers. 
# List contains the numbers which are accepted from user. 
# Filter should filter out all such numbers which are even. 
# Map function will calculate its square.
# Reduce will return addition of all that numbers.
# Input List = [5, 2, 3, 4, 3, 4, 1, 2, 8, 10]
# List after filter = [2, 4, 4, 2, 8, 10]
# List after map = [4, 16, 16, 4, 64, 100]
# Output of reduce = 204


from functools import reduce

# def even(numList):
#     if numList % 2 == 0:
#         return True
#     else:
#         return False

even = lambda numList: True if numList % 2 == 0 else False

# def square(numList):
#     return numList * numList

square = lambda numList: numList * numList

# def add(num1, num2):
#     return num1 + num2

add = lambda num1, num2: num1 + num2

def main():
    numList = list()
    count = int(input("Enter the number of elements in list: "))

    for i in range(1, count+1):
        num = int(input("Enter the number: "))
        numList.append(num)
    print("Numbers in list: ",numList)

    fData = list(filter(even, numList))
    print("Data after filter: ",fData)

    mData = list(map(square, fData))
    print("Data after map: ",mData)

    rData = reduce(add, mData)
    print("Data after reduce:",rData)


if __name__ == "__main__":
    main()