# 4.Write a program which accept N numbers from user and store it into List. 
# Accept one another
# number from user and return frequency of that number from List.
# Input : Number of elements : 11
# Input Elements : 13 5 45 7 4 56 5 34 2 5 65
# Element to search : 5
# Output : 3

def numberFreq(numberList):
    searchElement = int(input("Element to search: "))
    count = 0
    for i in numberList:
        if i == searchElement:
            count = count + 1
    return count


def main():
    count = int(input("Number of elements: "))
    numberList = []

    for i in range(1, count+1):
        num = int(input("Enter number: "))
        numberList.append(num)

    ans = numberFreq(numberList)
    print(ans)

if __name__ == "__main__":
    main()