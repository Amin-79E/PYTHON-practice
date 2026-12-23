import random

def main():
    

    while True:
        try:
            level = int(input("Level: "))
            if level <= 0:
                continue
        except ValueError:
            continue
        else:
            break

    n = random.randint(1, level)

    while True:
        try:
            guess = int(input("Guess: "))
            if guess <= 0:
                continue
            elif n < guess:
                print("Too large!")
            elif n > guess:
                print("Too small!")
            elif n == guess:
                print("Just right!")
                break

        except ValueError:
            continue
    
main()
