# 5. Write a lambda function using reduce() which accepts a list of numbers 
# and returns the maximum
# element.
from functools import reduce

# def max(a,b):
#     if a > b:
#         return a
#     else:
#         return b

max = lambda a,b : a if a > b else b

def main():
    data = [49,55,20,22]
    rData = reduce(max, data)
    print("Maximum number: ",rData)

if __name__ == "__main__":
    main()