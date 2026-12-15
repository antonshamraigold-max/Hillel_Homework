import string

text = input("Введіть діапазон: ")
first, last = text.split("-")
first = string.ascii_letters.find(first)
last = string.ascii_letters.find(last)
print(string.ascii_letters[first:last + 1])