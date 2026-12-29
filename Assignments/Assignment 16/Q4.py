# 4.Write a program which display 5 times Marvellous on screen.
# Output : Marvellous
# Marvellous
# Marvellous
# Marvellous
# Marvellous

def display(string):
    for i in range(1,6):
        print(string)

def main():
    string = input("Enter a string: ")
    display(string)

if __name__ == "__main__":
    main()