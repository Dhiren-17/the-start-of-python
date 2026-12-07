while True:
    try:
        number = int(input("Enter an integer: "))

        if number > 0:
            print("Positive")
            
        elif number < 0 and number!=-1:
            print("Negative")
        
        elif number==-1:
            break
            
        else:
            print("Zero")
            
            
    except ValueError:
        print("Please enter a valid integer")
