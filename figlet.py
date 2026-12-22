from pyfiglet import Figlet
import sys
import random

figlet = Figlet()

opt = ["--font" ,"-f"]


if(len(sys.argv) > 3 or len(sys.argv) == 2):
    sys.exit("Invalid usage")


if(len(sys.argv) == 1):
    rndFont = random.choice(figlet.getFonts())
    figlet.setFont(font=rndFont)
    text = input("Input: ")
    print("Output: ")
    print(figlet.renderText(text))


if(len(sys.argv) == 3):
    if (sys.argv[1] not in opt ):
        sys.exit("Invalid usage")

    else:
        if(sys.argv[2] not in figlet.getFonts()):
            sys.exit("Invalid usage")

        else:
            text = input("Input: ")
            f = sys.argv[2]
            figlet.setFont(font=f)
            print("Output: ")
            print(figlet.renderText(text))

