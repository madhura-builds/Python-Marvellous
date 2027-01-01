# 3.Write a program which contains filter(), map() and reduce() in it. 
# Python application which contains one list of numbers. 
# List contains the numbers which are accepted from user. 
# Filter should filter out all such numbers which greater than or equal to 
# 70 and less than or equal to 90. 
# Map function will increase each number by 10. 
# Reduce will return product of all that
# numbers.
# Input List = [4, 34, 36, 76, 68, 24, 89, 23, 86, 90, 45, 70]
# List after filter = [76, 89, 86, 90, 70]
# List after map = [86, 99, 96, 100, 80]
# Output of reduce = 6538752000

from functools import reduce

# def filterFunction(num):
#     if num >= 70 and num <= 90:
#         return True
#     else:
#         return False

filterFunction = lambda num: True if num >= 70 and num <= 90 else False


# def mapFunction(num):
#     return num + 10

mapFunction = lambda num: num + 10

# def reduceFunction(num1, num2):
#     return num1 * num2

reduceFunction = lambda num1, num2: num1 * num2

def main():
    numberList = []
    count = int(input("Enter the number of elements in list: "))
    for i in range(1, count+1):
        num = int(input("Enter the numbers: "))
        numberList.append(num)
    print("Numbers in list are: ",numberList)

    fData = list(filter(filterFunction, numberList))
    print("Data after filter: ",fData)

    mData =  list(map(mapFunction, fData))
    print("Data after map: ",mData)

    rData = reduce( reduceFunction, mData)
    print("Data after reduce: ",rData)

if __name__ == "__main__":
    main()
