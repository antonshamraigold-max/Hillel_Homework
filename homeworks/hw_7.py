#-------------------Варіант 1--------------------------
number_1 = float(input ("Введіть перше число: "))
operation = input("Яку дію виконати?: ")
number_2 = float(input("Введіть друге число: "))
if operation == "/":
    if number_2 == 0:
        print("Ділити на 0 не можна!")
    else:
        print("Відповідь: ", number_1 / number_2)
elif operation == "*":
    print("Відповідь: ", number_1 * number_2)
elif operation == "+":
    print("Відповідь: ", number_1 + number_2)
elif operation == "-":
    print("Відповідь: ", number_1 - number_2)
else:
    print("Ви ввели не правильну дію!")
#-------------------Варіант 2--------------------------
number_1 = float(input ("Введіть перше число: "))
operation = input("Яку дію виконати?: ")
number_2 = float(input("Введіть друге число: "))
match operation:
    case "/":
        if number_2 == 0:
            print("Ділити на 0 не можна!")
        else:
            print("Відповідь: ", number_1 / number_2)
    case "*":
        print("Відповідь: ", number_1 * number_2)
    case "+":
        print("Відповідь: ", number_1 + number_2)
    case "-":
        print("Відповідь: ", number_1 - number_2)
    case _:
        print("Ви ввели не правильну дію!")