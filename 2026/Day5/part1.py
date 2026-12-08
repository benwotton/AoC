import itertools
import re

with open("input.txt", "r") as file:
    operations = file.read().split()
    
operation_funcs = []
for operation in operations:
    if re.match("\\[[0-9]\\]", operation):
        func = lambda number, a=operation[1]: int(str(number) + str(a))

    elif re.match("\\[\\*[0-9]\\]", operation):
        func = lambda number, a=operation[2]: number * int(a)

    elif re.match("\\[\\/[0-9]\\]", operation):
        func = lambda number, a=operation[2]: number // int(a)

    elif re.match("\\[[0-9]->[0-9]\\]", operation):
        func = lambda number, a=operation[1], b=operation[4]: int(str(number).replace(a, b))

    elif re.match("\\[oct\\]", operation):
        func = lambda number: int(oct(number)[2:])

    elif re.match("\\[bksp\\]", operation):
        func = lambda number: int("0" + str(number)[:-1])

    operation_funcs.append(func)

numbers = set()
for combination in itertools.product(operation_funcs, repeat=3):
    number = 0
    for func in combination:
        number = func(number)
        numbers.add(number)

print(sum(numbers))
