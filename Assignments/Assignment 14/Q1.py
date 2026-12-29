# 1. Write a lambda function which accepts one number and 
# returns square of that number.

square = lambda number: number * number


def main():
    number = int(input("Enter a number: "))
    ans = square(number)
    print("Square of",number,"is:",ans)

if __name__ == "__main__":
    main()