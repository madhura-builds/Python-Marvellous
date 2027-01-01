# 8. Write a program which accept one number and display below pattern.
# Input : 5
# Output : 1
# 1 2
# 1 2 3
# 1 2 3 4
# # 1 2 3 4 5


def display(num):
    for i in range(1, num+1, 1):
        for j in range(i):
            print(i, end="  ")
        print()

def main():
    num = int(input("Enter a number: "))
    display(num)

if __name__ == "__main__":
    main()