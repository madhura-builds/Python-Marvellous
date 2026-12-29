from functools import reduce

checkeven = lambda no: no % 2 == 0

increment = lambda no : no +1

addition = lambda a,b : a + b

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