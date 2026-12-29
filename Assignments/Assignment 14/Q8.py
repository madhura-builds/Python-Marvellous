# 8. Write a lambda function which accepts two numbers and returns addition.


add = lambda a,b: a+b

def main():
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))
    ans = add(num1,num2)
    print("Addition of",num1,"and",num2,"is:",ans)

if __name__ == "__main__":
    main()