# 2. Write a lambda function which accepts one number and 
# returns cube of that number.

cube = lambda number: number * number * number

def main():
    number = int(input("Enter a number: "))
    ans = cube(number)
    print("Cube of",number,"is:",ans)

if __name__ == "__main__":
    main()
