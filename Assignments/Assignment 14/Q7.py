# 7. Write a lambda function which accepts one number and returns True 
# if divisible by 5.

divisibleBy5 = lambda num: True if num % 5 == 0 else False


def main():
    num = int(input("Enter a number: "))
    ans = divisibleBy5(num)
    print(ans)

if __name__ == "__main__":
    main()