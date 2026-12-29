# 9. Write a lambda function which accepts two numbers and 
# returns multiplication.


mul = lambda num1,num2: num1 * num2

def main():
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))
    ans = mul(num1,num2)
    print("Multiplication of",num1,"and",num2,"is:",ans)


if __name__ == "__main__":
    main()