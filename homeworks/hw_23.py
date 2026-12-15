from collections import Counter

text = "python python java python c++ java python c++ javascript c++"
languages = text.split()
lang_counts = Counter(languages)
print(lang_counts)
print(lang_counts.most_common(2))