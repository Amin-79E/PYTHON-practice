import sys

if len(sys.argv) < 2:
   print("Error, too few arguments, remember to input your name.")

elif len(sys.argv) > 2:
    print("Too many arguments.")

else:
    print("Hello,", sys.argv[1])

