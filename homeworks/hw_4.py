price = float(input("Введить ціну: "))
discount = float(input("Видить вашу знижку: "))
suma = price - (price * discount / 100)
print("Ціна зі знижкою:", round(suma, 2))