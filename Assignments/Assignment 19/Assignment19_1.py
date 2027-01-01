# 1.Write a program which contains one lambda function which accepts 
# one parameter and return  power of two.  
# Input : 4 Output : 16  
# Input : 6 Output : 64 


# def square(num):
#     return num ** 2

square = lambda num: num ** 2

def main():
    num = int(input("Enter a number: "))
    ans = square(num)
    print("Square of",num,"is:",ans)


if __name__ == "__main__":
    main()