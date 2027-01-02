# 5: Design a Python application that creates two threads named Thread1 
# and Thread2.
# • Thread1 should display numbers from 1 to 50.
# • Thread2 should display numbers from 50 to 1 in reverse order.
# • Ensure that:
# ◦ Thread2 starts execution only after Thread1 has completed.
# • Use appropriate thread synchronization

import threading

def thread1Function():
    for i in range(1, 51):
        print(i,end= " ")
    print()

def thread2Function():
    for i in range(50, 0, -1):
        print(i,end= " ")
    print()

def main():
    print("Main thread...")
    thread1 = threading.Thread(target = thread1Function, name = "Thread1")
    thread2  = threading.Thread(target= thread2Function, name = "Thread2")

    thread1.start()
    thread1.join()

    thread2.start()
    thread2.join()

if __name__ == "__main__":
    main()