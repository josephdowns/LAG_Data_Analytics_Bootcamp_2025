while True:
    prompt = input("Please enter a whole number: ")
    try:
        if int(prompt.strip()) % 2 == 0:
            print("This number is even.")
        else:
            print("This number is odd.")
        break
    except ValueError:
        print("Whoops!")