#----------------------Варіант_1----------------------------
color = input("Введіть колір світлофора 'red', 'yellow', 'green': ").lower()
if color == "red":
    print("Треба зупинитися!")
elif color == "yellow":
    print("Очікуй або приготуйся!")
elif color == "green":
    print("Рух дозволено!")
else:
    print("Невідомий сигнал!")
#----------------------Варіант_2----------------------------
color = input("Введіть колір світлофора 'red', 'yellow', 'green': ").lower()
match color:
    case "red":
        print("Треба зупинитися!")
    case "yellow":
        print("Очікуй або приготуйся!")
    case "green":
        print("Рух дозволено!")
    case _:
        print("Невідомий сигнал!")