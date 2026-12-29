def area(radius, pi):
    result = None
    result = pi * radius * radius
    return result

def main():
    ans = area(10.5,3.14)
    print(area)

    ans = area(3.14,10.5)
    print(area)

if __name__ == "__main__":
    main()