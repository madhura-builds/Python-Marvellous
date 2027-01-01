# 1.Write a program which accept N numbers from user and store it into List. 
# Return addition of all
# elements from that List.
# Input : Number of elements : 6
# Input Elements : 13 5 45 7 4 56
# Output : 130


def displayAddition(numbersList):
    total = 0
    for no in numbersList:
        total = total + no
    return total


def main():
    count = int(input("Enter how many numbers: "))
    numbersList = list()
    
    for i in range(1, count+1):
        numbers = int(input("Enter numbers: "))
        numbersList.append(numbers)

    ans = displayAddition(numbersList)
    print("Addition of elements of list:",ans)
    

if __name__ == "__main__":
    main()