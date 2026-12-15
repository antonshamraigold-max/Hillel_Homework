day1_users = ["alice", "bob", "charlie", "david", "alice", "eva"]
day2_users = ["bob", "frank", "eva", "george", "charlie", "charlie"]
set_1 = set(day1_users)
set_2 = set(day2_users)
print("Всі унікальні користувачі за два дні: ", list(set_1 | set_2))
print("Користувачі що заходили у перший і другий день: ", set_1 & set_2)
print("Користувачі що за[одили тільки у перший день: ", set_1 - set_2)