import marvellouslist

def main():
    data = []
    size = int(input("Enter no of elements: "))

    print("Please enter the elements: ")

    for i in range(size):
        no = int(input())
        data.append(no)

    answer = marvellouslist.summation(data)

    print("Summation is : ",answer)

if __name__ == "__main__":
    main()