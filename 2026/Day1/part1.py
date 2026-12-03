from collections import defaultdict

with open("input.txt", "r") as file:
    numbers = list(map(int, file.readlines()))

counts = defaultdict(int)
for number in numbers:
    counts[number] += 1

sorted_counts = sorted(counts.items(), reverse=True, key=lambda item: item[1])
print(sorted_counts[0][0]*sorted_counts[1][0]*sorted_counts[2][0])
