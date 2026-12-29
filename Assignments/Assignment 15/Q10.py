# 10.Write a lambda function using filter() which accepts a list of numbers 
# and returns the count of even
# numbers.

# def evenCount(data):
#     count = 0

evenCount = lambda data : data % 2 == 0
    

def main():
    data = [659,89,88,100]
    fData = list(filter(evenCount,data))
    print("Data after filter: ",fData)
    count = len(fData)
    print("Count: ",count)

if __name__ == "__main__":
    main()