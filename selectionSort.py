import random

list = [random.randint(1, 100) for i in range(10)]
print(list)

count = 0

for i in range(len(list)):
    for j in range(len(list)):
        count += 1
        if list[i] < list[j]:
            list[i], list[j] = list[j], list[i]
print(count)
print(list)

count = 0
for i in range(len(list)):
    for j in range(i, len(list)):
        count += 1
        if list[i] < list[j]:
            list[i], list[j] = list[j], list[i]

print(count)
print(list)

count = 0
for i in range(len(list)):
    for j in range(i+1, len(list)):
        count += 1
        if list[i] < list[j]:
            list[i], list[j] = list[j], list[i]

print(count)
print(list)