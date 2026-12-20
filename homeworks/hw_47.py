number = input("Введіть число від 1 до 9: ")
if not number.isdigit() or int(number) < 1 or int(number) > 9:
    print("Потрібно ввести число від 1 до 9")
else:
    number = int(number)
    print("   _~_   " * number)
    print("  (o o)  " * number)
    print(" /  V  \\ " * number)
    print("/(  _  )\\" * number)
    print("  ^^ ^^  " * number)
