# 3: Design a Python application that creates two threads named EvenList 
# and OddList.
# • Both threads should accept a list of integers as input.
# • The EvenList thread should:
# ◦ Extract all even elements from the list.
# ◦ Calculate and display their sum.
# • The OddList thread should:
# ◦ Extract all odd elements from the list.
# ◦ Calculate and display their sum.
# • Threads should run concurrently.

import threading

def evenList(numList):
    total = 0
    print("Even elements in the list are: ")
    for i in numList:
        if i % 2 == 0:
            print(i, end="  ")
            total = total + i
    print("\nSum of even elements is:", total)

def oddList(numList):
    total = 0
    print("Odd elements in list are: ")
    for i in numList:
        if i % 2!= 0:
            print(i, end="  ")
            total = total + i
    print("\nSum of odd elements are:",total)


def main():
    numList = []
    count = int(input("Enter how many elements in list: "))

    for i in range(1, count+1):
        num = int(input("Enter the elements:"))
        numList.append(num)
    print(numList)

    evenListThread = threading.Thread(target = evenList, args = (numList,), name = "EvenList")
    oddListThread = threading.Thread(target = oddList, args = (numList,), name = "OddList")

    evenListThread.start()
    oddListThread.start()

    evenListThread.join()
    oddListThread.join()

if __name__ == "__main__":
    main()