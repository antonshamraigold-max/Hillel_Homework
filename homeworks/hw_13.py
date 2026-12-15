user_number = input("Введіть кількість чисел для відображення по Фібоначчі: ")
if not user_number.isdigit():
    print("Неправильно вказане число!")
else:
    user_number = int(user_number)
    a, b = 0, 1
    n = 0
    print("Перші", user_number, "чисел Фібоначчі:", end=" ")
    while n < user_number:
        if n < user_number - 1:
            print(a, end=", ")
        else:
            print(a)
        a, b = b, a + b
        n += 1