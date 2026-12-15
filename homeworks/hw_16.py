numbers = [1, 3, 4, 5, 6, 7]
if len(numbers) > 1:
    a = numbers.pop()
    numbers.insert(0, a)
print(numbers)