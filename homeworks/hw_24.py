import string
import keyword

name = input("Введіть назву змінної: ")
valid = True

if len(name) == 0:
    valid = False
elif len(name) > 1 and name == "_" * len(name):
    valid = False
elif name[0].isdigit():
    valid = False
elif name != name.lower():
    valid = False
elif name in keyword.kwlist:
    valid = False

for char in name:
    if char == " " or (char in string.punctuation and char != "_"):
        valid = False

print(valid)