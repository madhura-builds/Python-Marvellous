# 3.Write a program which accept N numbers from user and store it into List. 
# Return Minimum
# number from that List.
# Input : Number of elements : 4
# Input Elements : 13 5 45 7
# Output : 5


def minimum(numberList):
    minNumber = numberList[0]

    for i in numberList:
        if i < minNumber:
            minNumber = i
    return minNumber

def main():
    count = int(input("Enter how many number: "))
    numberList = list()

    for i in range(1, count + 1):
        number = int(input("Enter number:"))
        numberList.append(number)

    ans = minimum(numberList)
    print("Minimum number:",ans)

if __name__ == "__main__":
    main()