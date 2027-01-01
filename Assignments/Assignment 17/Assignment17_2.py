# 2. Write a program which accept one number and display below pattern.
# Input : 5
# Output : * * * * *
# * * * * *
# * * * * *
# * * * * *
# * * * * *


def displayPattern(num):
    for i in range(0,num):
        for j in range(0, num):
            print("*",end =" ")
        print()   #print("\n") is also used for new line

def main():
    num = int(input("Enter a number: "))
    displayPattern(num)


if __name__ == "__main__":
    main()