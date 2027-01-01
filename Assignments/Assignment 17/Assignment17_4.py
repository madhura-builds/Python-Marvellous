# 4.Write a program which accept one number form user and return addition
# of its factors.
# Input : 12 Output : 16 (1+2+3+4+6)

def factors(num):
    sum = 0
    print("Factors of", num, "are:")
    for i in range(1,num):
        if num % i == 0:
            print(i, end=" ")
            sum = sum + i 
    print()
    return sum
def main():
    num = int(input("Enter a number: "))
    ans = factors(num)
    print("Addition of factors of",num,"is:",ans)

if __name__ == "__main__":
    main()