import string

# text = input("Введіть ваш хештег: ")
# for char in string.punctuation:
#     text = text.replace(char, "")
# text = text.split()
# hasstag_list = []
# for word in text:
#     hasstag_list.append(word.capitalize())
# hasstag = "#"
# for word in hasstag_list:
#     if len(hasstag) + len(word) > 140:
#         break
#     hasstag = hasstag + word
# print(hasstag)

text = input("Введіть ваш хештег: ")
for char in string.punctuation:
    text = text.replace(char, "")
text = text.split()
hasstag_list = []
for word in text:
    hasstag_list.append(word.capitalize())
hasstag = "#" + "".join(hasstag_list)
print(hasstag[:140])