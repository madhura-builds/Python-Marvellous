#serial processing


def add(a,b):
    ans = a+b
    print("Addition is: ",ans) 

def sub(a,b):
    ans = a-b
    print("subtraction is: ",ans)

def main():
    print("Main thread started")

    add(11,10)
    sub(11,10)

    print("Main thread terminated")

if __name__ == "__main__":
    main()