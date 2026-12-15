year = int(input("Введіть рік для перевірки: "))
if year % 4 == 0 and year % 100 != 0:
    print("Рік є високосним.")
elif year % 400 == 0:
    print("Рік є високосним.")
else:
    print("Рік не є високосним.")