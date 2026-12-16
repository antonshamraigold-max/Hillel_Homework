text = input("Введіть рядок: ")
repeat = []

for ch in text:
    if text.count(ch) > 1 and ch not in repeat:
        repeat.append(ch)

if not repeat:
    print("Усі символи у рядку унікальні.")
else:
    chars = ", ".join(f"'{ch}'" for ch in repeat)
    print(f"Символи {chars} повторюються.")