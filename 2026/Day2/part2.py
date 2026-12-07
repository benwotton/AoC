from collections import defaultdict

with open("input.txt", "r") as file:
    program = file.read().strip()

counts = defaultdict(int)
for value in program:
    counts["roygbv".index(value)] += 1

distance = 6 * counts[0]
curr_pos = 0
for i in range(5, 0, -1):
    if counts[i] == 0:
        continue

    distance += ((i-curr_pos) % 6) + 6 * (counts[i]-1)
    curr_pos = i

print(distance)
