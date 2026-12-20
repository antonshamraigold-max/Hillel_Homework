number = input("Введіть число N: ")
if not number.isdigit():
    print("Потрібно ввести число: ")
else:
    number = int(number)
    print("Таблиця множення:")
    for x in range(1, number + 1):
        for y in range(1, number + 1):
            print(f"{x * y:3}", end="")
        print()