import os
import multiprocessing

def sumeven():
    print("sum even process started with PID: ",os.getpid())
    print("PID of parent of sumeven is: ",os.getppid())

def sumodd():
    print("sum odd process started with PID: ",os.getpid())
    print("PID of parent of sum odd is: ",os.getppid())

def main():
    print("Main process started with PID: ",os.getpid())

    print("PID of parent process of mian process is: ",os.getppid())
    
    t1 = multiprocessing.Process(target=sumeven)
    t2 = multiprocessing.Process(target=sumodd)

    t1.start()
    t2.start()

    t1.join()
    t2.join()

    print("Main process terminated")

if __name__ == "__main__":
    main()