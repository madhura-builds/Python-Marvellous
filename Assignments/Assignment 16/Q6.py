# 6.Write a program which accept number from user and check whether that 
# number is positive or
# negative or zero.
# Input : 11 Output : Positive Number
# Input : -8 Output : Negative Number
# Input : 0 Output : Zero

def displayNum(num):
    if num > 0:
        print("Positive number.")
    elif num < 0:
        print("Negative number.")
    else:
        print("Zero.")


def main():
    num = int(input("Enter a number: "))
    displayNum(num)

if __name__ == "__main__":
    main()