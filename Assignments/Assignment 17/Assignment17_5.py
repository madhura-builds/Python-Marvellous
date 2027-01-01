# 5.Write a program which accept one number for user and check whether 
# number is prime or not.
# Input : 5 Output : It is Prime Number

def chkPrime(num):
    count = 0
    if num <= 1:
        print("Number is not prime number.")
        return
    for i in range(1,num + 1):
        if num % i == 0:
            count = count + 1
    if count == 2:
        print("Number is prime")
    else:
        print("number is not prime.")
    

def main():
    num = int(input("Enter a number: "))
    chkPrime(num)

if __name__ == "__main__":
    main()