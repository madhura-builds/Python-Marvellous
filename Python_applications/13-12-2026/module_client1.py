import arithmetic
def main():    
    Value1 = int(input("Enter first number: "))
    Value2 = int(input("Enter first number: "))

    Ans = arithmetic.Addition(Value1,Value2)
    print("Addition is: ",Ans)

    Ans = arithmetic.Substraction(Value1,Value2)
    print("Substraction is: ",Ans)

if __name__ == "__main__": #starter
    main()