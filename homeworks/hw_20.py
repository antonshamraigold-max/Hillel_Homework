import random
len_numb = random.randint(3, 10)
numbers = []
i = 0
while i < len_numb:
    numbers.append(random.randint(1, 100))
    i += 1
print(numbers)
new_numbers = [numbers[0], numbers[2], numbers[-2]]
print(new_numbers)