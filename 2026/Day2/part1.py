
with open("input.txt", "r") as file:
    program = file.read().strip()

distance = 0
curr_pos = 0
for value in program:
    next_pos = "roygbv".index(value)
    if curr_pos == next_pos:
        distance += 6
    else:
        distance += (next_pos - curr_pos) % 6

    curr_pos = next_pos

print(distance)
