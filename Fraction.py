def main():

    print("Fraction: cat/dog")

    while True:
        try:
            x,y = input("Fraction: ").split("/")
            x,y = int(x), int(y)
        
            if y<=0 or x<0 or x>y:
                continue #to skip to next iteration of the loop.
        
        except ValueError:
            print("Invalid input.")
            continue #to move out without doing anything.

        else:
            break

    percentage = round((x/y) *100)

    if percentage <= 1:
        print("E")
    elif percentage >= 99:
        print("F")
    else:
        print(f"{percentage}%")



main()