# 4. Write a lambda function using reduce() which accepts a list of numbers 
# and returns the addition of all elements.

from functools import reduce

# def add(a,b):
#      return a + b 

add = lambda a,b : a + b

def main():
    data = [1,2,3,4,5,6,7,8,9,10]
    print("Data: ",data)
    rData = reduce(add, data)
    print("Data after addition: ",rData)

if __name__ == "__main__":
    main()