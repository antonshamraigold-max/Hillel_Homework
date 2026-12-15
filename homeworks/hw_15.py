while True:
    print("Що намалювати?")
    print("1 - Квадрат, прямокутник")
    print("2 - Трикутник з основою внизу")
    print("3 - Трикутник з основою верху")
    print("4 - Квадрат, прямокутник з порожнинею в середині")
    print("0 - Вийти з програми")
    num_input = input("Введить цифру команди: ")
    if num_input == "0":
            print("До зустрічі, гарного дня!")
            break
    h = input("Введіть висоту: ")
    w = input("Введіть ширину: ")
    if not h.isdigit():
        print("Введена висота неправильна")
    elif not w.isdigit():
        print("Введена ширина неправильна")
    else:
        h = int(h)
        w = int(w)
        count = 1
        if num_input == "1":
            while count <= h:
                print("*" * w)
                count += 1
        elif num_input == "2":
            while count <= h:
                print("*" * count)
                count += 1
        elif num_input == "3":
            while count <= h:
                print("*" * w)
                w -= 1
                count += 1
        elif num_input == "4":
            while count <= h:
                if count == 1 or count == h:
                    print("*" * w)
                else:
                    print("*" + " " * (w - 2) + "*")
                count += 1

