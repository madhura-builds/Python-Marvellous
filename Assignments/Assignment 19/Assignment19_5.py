# 5.Write a program which contains filter(), map() and reduce() in it. 
# Python application which contains one list of numbers. 
# List contains the numbers which are accepted from user. 
# Filter should filter out all prime numbers. 
# Map function will multiply each number by 2. 
# Reduce will return Maximum number from that numbers. 
# (You can also use normal functions instead of
# lambda functions).
# Input List = [2, 70 , 11, 10, 17, 23, 31, 77]
# List after filter = [2, 11, 17, 23, 31]
# List after map = [4, 22, 34, 46, 62]
# Output of reduce = 62


from functools import reduce

def isPrime(num):
    if num <= 1:
        return False
    for i in range(2, num):
        if num % i == 0:
            return False
    return True

def mapFunction(num):
    return num * 2

def reduceFunction(num1, num2):
    return num1 if num1 > num2 else num2

def  main():
    numList = []
    count = int(input("Enter the number of elements in list: "))

    for i in range(1, count+1):
        num = int(input("Enter the number: "))
        numList.append(num)

    print("Numbers is list: ",numList)

    fData = list(filter(isPrime, numList))
    print("Data after filter: ",fData)

    mData = list(map(mapFunction, fData))
    print("Data after map: ",mData)

    rData = reduce(reduceFunction, mData)
    print("Data after reduce: ",rData)

if __name__ == "__main__":
    main()