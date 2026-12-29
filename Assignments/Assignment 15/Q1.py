# 1. Write a lambda function using map() which accepts a list of numbers 
# and returns a list of squares of each number.

# def square(data):
#     return data = data ** 2

squareList = lambda data : data ** 2

def main():
    data = [2,3,4,5,6]
    print("Data: ",data)
    mData = list(map(squareList, data))
    print("Data after map: ",mData)

if __name__ == "__main__":
    main()