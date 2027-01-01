# 1.Create on module named as Arithmetic which contains 4 functions as Add()
#  for addition, Sub()
# for subtraction, Mult() for multiplication and Div() for division. 
# All functions accepts two
# parameters as number and perform the operation. 
# Write on python program which call all the
# functions from Arithmetic module by accepting the parameters from user.


import Arithmetic 
def main():
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))

    ans = Arithmetic.add(num1,num2)
    print("Addition is:",ans)

    ans = Arithmetic.sub(num1,num2)
    print("Subtraction is:",ans)

    ans = Arithmetic.mult(num1,num2)
    print("Multiplication is:",ans)

    ans = Arithmetic.div(num1,num2)
    print("Division is:",ans)

if __name__ == "__main__":
    main()