#nested if
#Base QN
while True:
    q = input("\nQuestion (1-20) or 0 to Exit: ")

    if q == "0":
        break

    elif q == "1":
        num = int(input("Enter a number:"))
        if num > 0:
            if num % 2 == 0:
                print("Positive even number")
            else:
                print("Positive odd number")
        else:
            print("Not a positive number")
    elif q == "2":
        mark = int(input("Enter the mark:"))
        if mark >= 35:
            if mark >= 75:
                print("Distinction")
            else:
                print("Pass")
        else:
            print("Fail")