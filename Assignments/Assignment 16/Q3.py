# 3. Write a program which contains one function named as Add() which accepts
#  two numbers
# from user and return addition of that two numbers.
# Input : 11 5 Output : 16

def add(a,b):
    ans = 0
    ans = a + b
    return ans

def main():
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))
    ans = add(num1, num2)
    print("Addition of",num1,"and",num2,"is:",ans)

if __name__ == "__main__":
    main()