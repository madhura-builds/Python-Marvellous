# 5.Write a program which accept N numbers from user and store it into List. 
# Return addition of all
# prime numbers from that List. Main python file accepts N numbers from user 
# and pass each
# number to ChkPrime() function which is part of our user defined module 
# named as
# MarvellousNum. Name of the function from main python file should be 
# ListPrime().
# Input : Number of elements : 11
# Input Elements : 13 5 45 7 4 56 10 34 2 5 8
# Output : 54 (13 + 5 + 7 +2 + 5)

def ChkPrime(num):
    count = 0
    if num <= 1:
        return False
    for i in range(1, num+1):
        if num % i == 0:
            count = count + 1
    if count == 2:
        return True
    else:
        return False
