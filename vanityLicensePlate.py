def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def valid_length(s):
    if 2<= len(s) <=6:
        return 1
    else:
        return 0

def valid_start(s):
    if s[:2].isalpha():
        return 1
    else:
        return 0

def only_alphanumeric(s):
    if s.isalnum():
        return 1
    else:
        return 0

def valid_end(s):
    for i,c in enumerate(s):
        if c.isdigit():
            if c=="0":
                return 0 # failed for the first char should never be digit.

            if s[i:].isdigit():
                return 1
            else:
                return 0 # in case a letter came after the first digit.
    return 1 # all chars are alpha, in case are all checked and no digit is found.

def is_valid(s):
    if(valid_length(s) + valid_start(s) + only_alphanumeric(s) + valid_end(s)) == 4:
        return True
    else:
        return False




main()

