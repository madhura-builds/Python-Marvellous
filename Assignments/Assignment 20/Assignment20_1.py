# 1: Design a Python application that creates two separate threads named 
# Even and Odd.
# • The Even thread should display the first 10 even numbers.
# • The Odd thread should display the first 10 odd numbers.
# • Both threads should execute independently using the threading module.
# • Ensure proper thread creation and execution.


import threading

def evenNumbers():
    print("First 10 even numbers: ")
    for i in range(2, 21, 2):
        print(i, end="  ")
    print()   #move too next line after printing output

def oddNumbers():
    print("First 10 odd numbers: ")
    for i in range(1, 21, 2):
        print(i, end="  ")
    print()  #move too next line after printing output


def main():
    print("Main thread started...")
    #threads created
    even_thread = threading.Thread(target = evenNumbers, name = "Even")
    odd_thread = threading.Thread(target = oddNumbers, name = "Odd")

    #started threads
    even_thread.start()
    odd_thread.start()

    #wait for threads to complete execution
    even_thread.join()
    odd_thread.join()

if __name__ == "__main__":
    main()