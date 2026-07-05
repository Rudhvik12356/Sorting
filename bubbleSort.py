import random

list = [random.randint(1, 100) for i in range(10)]
print(list)
list1 = list
list2 = list
count = 0
swap = 0

for i in range(len(list)):
    for j in range(len(list) - 1):
        count += 1
        if list[j] > list[j + 1]:
            swap += 1
            list[j], list[j + 1] = list[j + 1], list[j]
print(list, count, swap)
list = [random.randint(1, 100) for i in range(10)]
print(list)
count = 0
swap = 0
for i in range(len(list)):
    for j in range(i + 1, len(list) - 1):
        count += 1
        if list[j] > list[j + 1]:
            swap += 1
            list[j], list[j + 1] = list[j + 1], list[j]
print(list, count, swap)
list = [random.randint(1, 100) for i in range(10)]
print(list)
count = 0
swap = 0
for i in range(len(list)):
    for j in range(i + 1, len(list) - i - 1):
        count += 1
        if list[j] > list[j + 1]:
            swap += 1
            list[j], list[j + 1] = list[j + 1], list[j]
print(list, count, swap)