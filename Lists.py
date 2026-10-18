def main():

    list = {}

    while True:
        try:
            item = input("").strip().lower()

        except EOFError:
            break

        else:
            list[item] = list.get(item, 0) +1


    for item in list:
        print(list[item], item)



main()