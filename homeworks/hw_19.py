numbers = [6]
if len(numbers) == 0:
    a = 0
else:
    a = numbers[-1]
b = sum(numbers[::2]) * a
print(b)
