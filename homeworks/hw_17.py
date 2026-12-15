numbers = [1, ]
if len(numbers) % 2 == 0:
    mid = len(numbers) // 2
    result = [numbers[:mid], numbers[mid:]]
    print(result)
else:
    len(numbers) % 2 == 1
    mid = len(numbers) // 2 + 1
    result = [numbers[:mid], numbers[mid:]]
    print(result)