user_number = input("Введіть ваше число: ")
if not user_number.isdigit():
    print("Неправильно введене число")
elif int(user_number) == 0:
    print("Кількість цифр: 1 сума цифр 0")
else: 
    user_number = int(user_number)
    count = 0
    total = 0
    while user_number > 0:
        digit = user_number % 10
        total += digit
        count += 1
        user_number //= 10
    print("Кількість цифр:", count, "сума цифр:", total)