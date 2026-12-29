import time
import multiprocessing

def sumeven(no):
    sum = 0
    print("sum even thread started.")
    for i in range(2, no, 2):
        sum = sum + i

    print("Sum of even elements: ",sum)

def sumodd(no):
    sum = 0
    print("sum odd thread started.")
    for i in range(1, no, 2):
        sum = sum + i

    print("Sum of odd elements: ",sum)

def main():
    print("Main thread started")
    startTime = time.perf_counter()

    t1 = multiprocessing.Process(target=sumeven,args = (9000000,))
    t2 = multiprocessing.Process(target=sumodd,args = (9000000,))

    t1.start()
    t2.start()

    t1.join()
    t2.join()

    endTime = time.perf_counter()
    print(f"Time required : {endTime-startTime:.4f}")
    print("Main thread terminated")

if __name__ == "__main__":
    main()