# 5. Write a lambda function which accepts one number and returns True 
# if number is even otherwise False.

def chkEven(num):
    if num % 2 == 0:
        return True
    else:
        return False

chkEven = lambda num: True if num % 2 == 0 else False

def main():
    num = int(input("Enter a number: "))
    ans = chkEven(num)
    print(ans)
if __name__ == "__main__":
    main()