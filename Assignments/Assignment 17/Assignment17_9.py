# 9. Write a program which accept number from user and return 
# number of digits in that number.
# Input : 5187934 Output : 7


def numberCount(num):
    count = 0
    for no in str(num):
        count = count + 1
    return count


def main():
    num = int(input("Enter a number: "))
    ans = numberCount(num)
    print(ans)

if __name__ == "__main__":
    main()