# 4. Write a lambda function which accepts two numbers and returns 
# minimum number.

min = lambda num1,num2 : num1 if num1 < num2 else num2

def main():
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))
    ans = min(num1,num2)
    print("Minimum number is:",ans)

if __name__ == "__main__":
    main()