# 10. Write a program which accept number from user and return addition
# of digits in that number.
# Input : 5187934 Output : 37


def displayAdd(num):
    total = 0
    for no in str(num):
        total = total + int(no)
    return total

def main():
    num = int(input("Enter a number: "))
    ans = displayAdd(num);
    print("Addition of",num,"is:",ans)

if __name__ == "__main__":
    main()