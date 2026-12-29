# 6. Write a lambda function using reduce() which accepts a list of numbers
#  and returns the minimum
# element.

from functools import reduce

# def min(a,b):
#     if a < b:
#         return a
#     else:
#         return b

min = lambda a,b : a if a < b else b

def main():
    data = [20,11,50,49]
    rData = reduce(min, data)
    print("Minimum number is:",rData)

if __name__ == "__main__":
    main()