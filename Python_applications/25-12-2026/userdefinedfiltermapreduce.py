
def checkeven(no):
    return no% 2 == 0

def increment(no):
    return no + 1

def add(a,b):
    return a+b

def filterX(Task, Elements):
    result = []

    for no in Elements:
        ret = Task(no)

        if (ret == True):
            result.append(no)

    return result

def mapX(Task, Elements):
    result = []

    for no in Elements:
        ret = Task(no)
        result.append(ret)

    return result

#  [3,5,7,9]
def reduceX(Task, Elements):
    ret = 0

    for no in Elements:
        ret = Task(ret, no)

    return ret


def main():
    data = [1,2,3,4,5,6,7,8,9]

    print("input data: ",data)

    fdata = list(filterX(checkeven, data))

    print("data after filter: ",fdata)   #2,4,6,8

    mdata = list(mapX(increment, fdata))

    print("data after map: ",mdata)     #3,5,7,9

    rdata = reduceX(add, mdata)

    print("data after reduce: ",rdata)

if __name__ == "__main__":
    main()