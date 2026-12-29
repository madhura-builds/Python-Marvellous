def summation(values):
    sum = 0
    
    for x in values:
        sum = sum + x
    
    return sum

def main():
    data = []
    size = int(input("Enter no of elements: "))

    print("Please enter the elements: ")

    for i in range(size):
        no = int(input())
        data.append(no)

    answer = summation(data)

    print("Summation is : ",answer)

if __name__ == "__main__":
    main()