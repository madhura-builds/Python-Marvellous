# 2. Write a lambda function using filter() which accepts a list of numbers 
# and returns a list of even numbers.

# def evenNo(data):
#         return data % 2 == 0

evenNo = lambda data: data % 2 == 0 

def main():
    data = [1,2,3,4,5,6,7,8,9,10]
    print("Data: ",data)
    fData = list(filter(evenNo, data))
    print("Data after filter: ",fData)

if __name__ == "__main__":
    main()