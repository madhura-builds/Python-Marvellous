# 10. Write a lambda function which accepts three numbers and 
# returns largest number.

# def largestNumber(num1,num2,num3):
#     if num1 > num2 and num1 >num3:
#         return num1
#     elif num2 > num3 and num2 > num1:
#         return num2
#     else:
#         return num3

largestNumber = lambda num1, num2, num3: num1 if num1 >= num2 and num1 >= num3 else (num2 if num2 >= num1 and num2 >= num3 else num3)

def main():
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))
    num3 = int(input("Enter third number: "))
    ans = largestNumber(num1,num2,num3)
    print("Largest number: ",ans)
        

if __name__ == "__main__":
    main()