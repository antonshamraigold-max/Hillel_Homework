orders = [["хліб", "молоко"], ["молоко", "хліб"], ["сік", "хліб"], ["хліб", "молоко"]]
unique = set()
i = 0
while i < len(orders):
    unique.add(frozenset(orders[i]))
    i += 1
print("Кількість унікальних замовлень:", len(unique))
