# 5.Write a program which accept N numbers from user and store it into List. 
# Return addition of all
# prime numbers from that List. Main python file accepts N numbers from user 
# and pass each
# number to ChkPrime() function which is part of our user defined module 
# named as
# MarvellousNum. Name of the function from main python file should be 
# ListPrime().
# Input : Number of elements : 11
# Input Elements : 13 5 45 7 4 56 10 34 2 5 8
# Output : 54 (13 + 5 + 7 +2 + 5)

import MarvellousNum

def ListPrime(numberList):
    total = 0
    for num in numberList:
        if MarvellousNum.ChkPrime(num):
            total = total + num
    return total

def main():
    count = int(input("Enter the number of elements: "))
    numberList = list()

    for i in range(1, count+1):
        number = int(input("Enter elements:"))
        numberList.append(number)

    ans = ListPrime(numberList)
    print(ans)


if __name__ == "__main__":
    main()