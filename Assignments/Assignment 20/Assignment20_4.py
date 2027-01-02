# 4: Design a Python application that creates three threads named Small, 
# Capital, and
# Digits.
# • All threads should accept a string as input.
# • The Small thread should count and display the number of lowercase characters.
# • The Capital thread should count and display the number of uppercase characters.
# • The Digits thread should count and display the number of numeric digits.
# • Each thread must also display:
# ◦ Thread ID
# ◦ Thread Name

import threading

def lowerCase(newString):
    total = 0
    for i in newString:
        if i.islower():
            print(i,"is lower case")
            total = total + 1
    print("Total lower case characters:",total)

    print("Thread ID:",threading.get_ident())
    print("Thread Name:",threading.current_thread().name)


def upperCase(newString):
    total = 0
    for i in newString:
        if i .isupper():
            print(i,"is upper case")
            total = total + 1
    print("Total upper case characters:",total)

    print("Thread ID:",threading.get_ident())
    print("Thread Name:",threading.current_thread().name)

def chkDigit(newString):
    total = 0
    for i in newString:
        if i.isdigit():
            print(i,"is a digit")
            total = total + 1
    print("Total digits are:",total)

    print("Thread ID:",threading.get_ident())
    print("Thread Name:",threading.current_thread().name)

def main():
    newString = input("Enter a string:")
    print(newString)

    lowerCaseThread = threading.Thread(target = lowerCase, args = (newString,), name = "Small")
    upperCaseThread = threading.Thread(target = upperCase, args = (newString,), name = "Capital")
    digitThread = threading.Thread(target = chkDigit, args = (newString,), name = "Digits")

    lowerCaseThread.start()
    upperCaseThread.start()
    digitThread.start()

    lowerCaseThread.join() 
    upperCaseThread.join()
    digitThread.join()

if __name__ == "__main__":
    main()