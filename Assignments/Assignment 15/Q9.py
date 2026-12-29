# 9. Write a lambda function using reduce() which accepts a list of numbers 
# and returns the product of all
# elements.

from functools import reduce

def productNumbers(a,b):
    return a * b

def main():
    data = [10,20,30]
    rData = reduce(productNumbers, data)
    print("Data after reduce: ",rData)

if __name__ == "__main__":
    main()