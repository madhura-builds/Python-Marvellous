# 6. Write a lambda function which accepts one number and returns True 
# if number is odd otherwise False.

chkOdd=lambda num : True if num % 2 != 0 else False
 

def main():
    num = int(input("Enter a number: "))
    ans = chkOdd(num)
    print(ans)

if __name__ == "__main__":
    main()