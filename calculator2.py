hist_list = []

while True:

    print("to continue with last equal choose '+-'")
    operator = input("Enter an operator (+, -, *, /,**,%,//)\nor 'exit', 'history'")


    if operator == "history":
        print(hist_list)
        continue

    try:
        temporary = input("Enter a number: ")  # A temporary valid gets entered
        if temporary == "+-":     #Statement asked
            if hist_list:       #Check for if list has any numbers
                n1 = hist_list[-1]   #n1 gets equalized to last number on the list
            else:
                print("No history yet.")
                continue
        else:
            n1 = float(temporary)     #if +- operator not selected user continues from here
    except ValueError:
        print("invalid.")
        continue

    try:
        n2 = float(input("Enter another number: "))
    except ValueError:
        print("invalid.")
        continue

    if operator == "exit":
        print("Program closing...")
        break

    elif operator == "/":
        if n2 == 0:
            print("Invalid. Division by zero.")
            continue

        a = n1 / n2
        print(f"It equals {a:.2f}")
        hist_list.append(a)

    elif operator == "+":
        a = n1 + n2
        print(f"It equals {a:.2f}")
        hist_list.append(a)

    elif operator == "-":
        a = n1 - n2
        print(f"It equals {a:.2f}")
        hist_list.append(a)

    elif operator == "**":
        a = n1 ** n2
        print(f"It equals {a:.2f}")
        hist_list.append(a)

    elif operator == "%":
        a = n1 % n2
        print(f"It equals {a:.2f}")
        hist_list.append(a)

    elif operator == "//":
        a = n1 // n2
        print(f"It equals {a:.2f}")
        hist_list.append(a)

    elif operator == "*":
        a = n1 * n2
        print(f"It equals {a:.2f}")
        hist_list.append(a)

    elif operator == "stats":
        total = len(hist_list)
        print("total calculations:", total)

    else:
        print("Invalid operator.")
