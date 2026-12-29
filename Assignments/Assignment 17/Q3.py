# 3. Write a program which accept one number from user and 
# return its factorial.
# Input : 5 Output : 120 
# fact of 5 is: 5*4*3*2*1


def factorial(num):
    fact = 1
    for i in range(num, 0, -1):
        fact = fact * i
    return fact

def main():
    num = int(input("Enter a number: "))
    ans = factorial(num)
    print("Factorial is:",ans)

if __name__ == "__main__":
    main()