user_number = input("Введіть позитивне число: ")
if not user_number.isdigit():
    print("Потрібно ввести позитивне число: ")
else:
    user_number = int(user_number)
    prime_number = True
    divisor = 2
    while divisor < user_number:
        if user_number % divisor == 0:
            prime_number = False
            break
        divisor += 1
    if prime_number == True:
        print("Введене число просте!")
    else:
        print("Введене число непросте!")