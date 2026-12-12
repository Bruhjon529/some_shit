import random

def main():
    lst = []
    while len(lst) < 6:
        num = random.randint(1, 49)
        if num not in lst:
            lst.append(num)
    lst = map(str, lst)
    lst = " ".join(lst)
    print(lst)

while True:
    main()
    input("Press <ENTER> to draw again.")
    print()