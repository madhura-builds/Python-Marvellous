# 10. Write a program which accept name from user and display length of 
# its name.
# Input : Marvellous Output : 10

def nameCount(name):
    for length in name:
        # print("Length of name is:",len(name))
        length = len(name)
        return length

def main():
    name = input("Enter a name: ")
    print("Name is:",name)
    ans = nameCount(name)

    print("Length of name is:",ans)
    

if __name__ == "__main__":
    main()