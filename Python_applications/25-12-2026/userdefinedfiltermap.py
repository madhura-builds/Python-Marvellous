
def checkeven(no):
    return no% 2 == 0

def increment(no):
    return no + 1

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


def main():
    data = [1,2,3,4,5,6]

    print("input data: ",data)

    fdata = list(filterX(checkeven, data))

    print("data after filter: ",fdata)

    mdata = list(mapX(increment, fdata))

    print("data after map: ",mdata)

if __name__ == "__main__":
    main()