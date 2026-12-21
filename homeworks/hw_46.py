text = input("Введіть текст: ")
text = text.split()
if not text:
    print("Потрібно вести текст!")
else:
    text.reverse()
    text[0] = text[0].capitalize()
    text[-1] = text[-1].lower()
    result = " ".join(text)
    print("Перевернута строка:", result)