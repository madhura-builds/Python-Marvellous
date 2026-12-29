Age = int(input("Enter your age: "))

if((Age >= 0) and (Age <= 10)):
    print("Ticket is Free")
elif((Age >= 11) and (Age <= 40)):
    print("Ticket is 1000")
elif((Age >= 41) and (Age <= 65)):
    print("Ticket is 700")
else:
    print("Ticket is 500 ")