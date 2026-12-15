numbers = [0, 1, 0, 2, 0, 3]
a = numbers.count(0)
i = 0
while i < a:
    numbers.remove (0)
    i += 1
i = 0    
while i < a:
    numbers.append(0)
    i += 1
print(numbers)