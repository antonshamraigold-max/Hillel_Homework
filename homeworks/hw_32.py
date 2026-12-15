def common_elements():
    list_3 = list(range(0, 100, 3))
    list_5 = list(range(0, 100, 5))
    res = set(list_3) & set(list_5)
    return res

assert common_elements() == {0, 75, 45, 15, 90, 60, 30}
print("ОК")