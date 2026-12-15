number = input("Введіть ціле число: ")
if not number.isdigit():
    print("Потрібно ввести число!")
else:
    number = int(number)
    while number > 9:
        dobutok = 1
        while number > 0:
            number, digit = divmod(number, 10)
            dobutok *= digit
        number = dobutok
    print(number)