# 2. Write a program which contains one function named as ChkNum() which 
# accept one
# parameter as number. If number is even then it should display “Even number” 
# otherwise
# display “Odd number” on console.
# Input : 11 Output : Odd Number
# Input : 8 Output : Even Number

def chkNum(number):
    if number % 2 == 0:
        print(number,"is Even number.")
    else:
        print(number,"is odd number.")

def main():
    number = int(input("Enter a number: "))
    chkNum(number)


if __name__ == "__main__":
    main()