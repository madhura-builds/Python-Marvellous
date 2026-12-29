from functools import reduce

def checkeven(no):
    return no % 2 == 0

def increment(no):
    return no +1

def addition(a,b):
    return a + b

def main():
    data = [1,2,3,4,5,6]
    print("Input data: ",data)

    fData = list(filter(checkeven, data))

    print("Data after filter: ",fData)

    mData = list(map(increment, fData))

    print("Data after map: ",mData)

    rData = reduce(addition, mData)

    print("Data after reduce: ",rData)

if __name__ == "__main__":
    main()