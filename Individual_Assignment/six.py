while True:
    try:
        mark = int(input("Enter a valid percentage mark (0-100): "))
        if 0 <= mark <= 100:
            print(f"Mark recorded: {mark}")
            break
        else:
            print("Invalid mark. Enter a value between 0 and 100.")
    except ValueError:

        print("Error: Please enter a number, not words.")