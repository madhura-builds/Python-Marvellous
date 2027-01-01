# 8. Write a program which accept number from user and print that 
# number of “*” on screen.
# Input : 5 Output : * * * * *

def displayStar(num):
    for i in range(0, num):
        print("*", end =" ")


def main():
    num = int(input("Enter a number: "))
    displayStar(num)

if __name__ == "__main__":
    main()