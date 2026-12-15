seconds = input("Введіть ваше число від 0 до 8639999: ")
if not seconds.isdigit():
    print("Потрібно ввести число від 0 до 8639999!")
else:
    seconds = int(seconds)
    if 0 <= seconds < 8640000:
        days, sec_1 = divmod(seconds, 86400)
        hours, sec_2 = divmod(sec_1, 3600)
        minutes, sec_3 = divmod(sec_2, 60)
        if days % 10 == 1 and days % 100 != 11:
            word = "день"
        elif 2 <= days % 10 <= 4 and not 12 <= days % 100 <= 14:
            word = "дні"
        else:
            word = "днів"
        print(f"{days} {word} {str(hours).zfill(2)}:{str(minutes).zfill(2)}:{str(sec_3).zfill(2)}")
    else:
        print("Ваше число більше ніж 8639999")