money = input("Введіть суму котру хочете зняти: ")
money = money.replace(",", ".")
if not money.replace(".", "", 1).isdigit():
    print("Введіть коректну суму!")
else:
    cents = int(round(float(money) * 100))
    nominals = [50000, 20000, 10000, 5000, 2000, 1000, 500, 200, 100, 50, 20, 10, 5, 2, 1]
    banknot = 0
    coins = 0
    result = []
    for d in nominals:
        count, cents = divmod(cents, d)
        if count > 0:
            nominal = d // 100 if d % 100 == 0 else d / 100
            result.append(f"{count} x {nominal}")
            if d >= 500:
                banknot += count
            else:
                coins += count

    print("Кількість банкнот:", banknot)
    print("Кількість монет:", coins)
    print("Склад суми:")
    for line in result:
        print(line)