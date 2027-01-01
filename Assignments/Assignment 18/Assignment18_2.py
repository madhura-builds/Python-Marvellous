# 2.Write a program which accept N numbers from user and store it into List. 
# Return Maximum
# number from that List.
# Input : Number of elements : 7
# Input Elements : 13 5 45 7 4 56 34
# Output : 56


def maximum(numberList):
    maxNumber = numberList[0]

    for i in numberList:
        if i > maxNumber:
            maxNumber = i

    return maxNumber

def main():
    numberList = []
    count = int(input("Enter how many numbers you want in list: "))

    for i in range(1, count+1):
        num = int(input("Enter numbers:"))
        numberList.append(num)

    ans = maximum(numberList)
    print("Maximum number:",ans)

if __name__ == "__main__":
    main()