# 8. Write a lambda function using filter() which accepts a list of numbers 
# and returns a list of numbers
# divisible by both 3 and 5.

def newList(data):
    return (data % 3 == 0) and (data % 5 == 0)

def main():
    data = [156,30,15,9,40] 
    print(data)
    fData = list(filter(newList, data))
    print("Data after filter: ",fData)

if __name__ == "__main__":
    main()