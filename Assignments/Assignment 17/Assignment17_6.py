# 6. Write a program which accept one number and display below pattern.
# Input : 5
# Output : * * * * *
# * * * *
# * * *
# * *
# *

def displayStar(num):
    for i in range(num, 0, -1):
        for j in range(i):
            print("*",end=" ")
        print()

def main():
    num = int(input("Enter a number: "))
    displayStar(num)

if __name__ == "__main__":
    main()