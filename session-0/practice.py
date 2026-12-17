def lenth(n):
    if len(n) <=2:
        return True

items = ["", "apple", "123", "banana", "4"]
words_only = list(filter(lenth, items))

print(words_only)


