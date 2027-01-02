# 2: Design a Python application that creates two threads named EvenFactor 
# and OddFactor.
# • Both threads should accept one integer number as a parameter.
# • The EvenFactor thread should:
# ◦ Identify all even factors of the given number.
# ◦ Calculate and display the sum of even factors.
# • The OddFactor thread should:
# ◦ Identify all odd factors of the given number.
# ◦ Calculate and display the sum of odd factors.
# • After both threads complete execution, the main thread should display the
#  message: “Exit from main”

import threading
import time


def evenFactors(num):
    total = 0
    print("Even factors of",num,"are:")
    for i in range(1, num+1):
        if num % i == 0 and i % 2 == 0:
            print(i, end="  ")
            total = total + i
    print("\nSum of even factors are:",total)
    print()  #move too next line after printing output

def oddFactors(num):
    total = 0
    print("Odd factors of",num,"are: ")
    for i in range(1, num+1):
        if num % i == 0 and i % 2 != 0:
            print(i, end="  ")
            total = total + i
    print("\nSum of odd factors are:",total)
    print()


def main():
    print("Main thread started...")
    num = int(input("Enter a number: "))

    evenFactorsThread = threading.Thread(target = evenFactors, args = (num,), name = "EvenFactor")
    oddFactorsThread = threading.Thread(target = oddFactors, args = (num,), name = "OddFactor")

    evenFactorsThread.start()
    oddFactorsThread.start()

    evenFactorsThread.join()
    oddFactorsThread.join()

    print("Exit from main")

if __name__ == "__main__":
    main()