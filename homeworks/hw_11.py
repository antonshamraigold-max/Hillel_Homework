while True:
    print("1 - Привітання")
    print("2 - Показ чисел від 1 до 10")
    print("3 - Сума чисел від 1 до вашого числа")
    print("0 - Вихід")
    num_input = input("Введіть номер команди: ")
    if num_input == "1":
        print("Привіт, гарного дня і настрою!")
    elif num_input == "2":
        number = 1
        while number <= 10:
            print(number)
            number += 1
    elif num_input == "3":
        user_number = input("Введіть ваше число: ")
        if not user_number.isdigit():
            print("Потрібно ввести число")
        else:
            user_number = int(user_number)
            number = 1
            total = 0
            while number <= user_number:
                total += number
                number += 1
            print("Сума:", total)
    elif num_input == "0":
        print("До зустрічі, гарного дня!")
        break
    else:
        print("Введена команда не розпізнана")