# 7. Write a lambda function using filter() which accepts a list of strings 
# and returns a list of strings
# having length greater than 5.

# def newList(data):
#     return len(data) > 5

newList = lambda data: len(data) > 5

def main():
    data = input("Enter strings: ").split(",")   #add comma separated strings
    # data = ["hello","ganesh","india","maharashtra","madhura"]
    print(data)
    fData = list(filter(newList, data))
    print("Data after filter: ",fData)

if __name__ == "__main__":
    main()