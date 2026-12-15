username = input("Введіть ваше ім'я: ")
email = input("Введіть вашу електронну пошту: ")
age = input("Введіть ваш вік: ")
password = input("Введіть ваш пароль: ")
valid = True
# Перевірка
if len(username) < 5:
    print("Введене імʼя менше 5 символів")
    valid = False
if username.find(" ") >= 0:
    print("Введене імʼя має пробіл")
    valid = False
if username[0].isdigit() == True:
    print("Введене імʼя не може починатися з цифри")
    valid = False
if email.count("@") != 1:
    print("Неправильно введено email")
    valid = False
if age.isdigit() == False:
    print("Неправильний вік")
    valid = False
elif int(age) < 16:
    print("Недостатньо років для продовження")
    valid = False
if len(password) < 8:
    print("Пароль не може бути менше 8 символів")
    valid = False
if password.find(" ") >= 0:
    print("Пароль не може містити пробіл")
    valid = False
if password == password[0] * len(password):
    print("Пароль не може складатися з одного й того ж символа")
    valid = False
if valid == True:
    print("Реєстрація пройшла вдало")
else:
    print("Реєстрація пройшла невдало")