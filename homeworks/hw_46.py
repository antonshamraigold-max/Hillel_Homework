#text = input("Введіть текст: ")
text = "Програмування це цікаво та корисно"
text = text.split()
text.reverse()
text[0] = text[0].capitalize()
text[-1] = text[-1].lower()
result = " ".join(text)
print("Перевернута строка:", result)