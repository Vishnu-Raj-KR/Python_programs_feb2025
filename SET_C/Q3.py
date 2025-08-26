lst1 = ["apple", "mango", "orange", "kiwi"]
lst2 = [100, 200]

result = {}
fill_value = 1

for i in range(len(lst1)):
    if i < len(lst2):
        result[lst1[i]] = lst2[i]
    else:
        result[lst1[i]] = fill_value
        fill_value += 1

print(result)
