# 2.Write a program which contains one lambda function which accepts 
# two parameters and return
# its multiplication.
# Input : 4 3 Output : 12
# Input : 6 3 Output : 18


# def mult(num1, num2):
#     return num1 * num2

mult = lambda num1,num2: num1 * num2

def main():
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))

    ans = mult(num1, num2)
    print("Multiplication of",num1,"and",num2,"is:",ans)

if __name__ == "__main__":
    main()