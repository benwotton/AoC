import itertools
import re

with open("input.txt", "r") as file:
    operations = file.read().split()
    
operation_funcs = []
for operation in operations:
    if re.match("\\[[0-9]\\]", operation):
        func = lambda number, a=operation[1]: int(str(number) + str(a)) if len(str(number) + str(a)) < 5 else number

    elif re.match("\\[\\*[0-9]\\]", operation):
        func = lambda number, a=operation[2]: number * int(a) if len(str(number * int(a))) < 5 else number

    elif re.match("\\[\\/[0-9]\\]", operation):
        func = lambda number, a=operation[2]: number // int(a) if len(str(number // int(a))) < 5 else number

    elif re.match("\\[[0-9]->[0-9]\\]", operation):
        func = lambda number, a=operation[1], b=operation[4]: int(str(number).replace(a, b))

    elif re.match("\\[oct\\]", operation):
        func = lambda number: int(oct(number)[2:]) if len(oct(number)[2:]) < 5 else number

    elif re.match("\\[bksp\\]", operation):
        func = lambda number: int("0" + str(number)[:-1]) if len(str(int("0" + str(number)[:-1]))) < 5 else number

    operation_funcs.append(func)

numbers = set()
last_numbers = {0}
new_numbers = set()
while last_numbers != new_numbers:
    for number in last_numbers:
        for func in operation_funcs:
            if func(number) not in numbers:
                new_numbers.add(func(number))

    for number in new_numbers:
        numbers.add(number)

    last_numbers = new_numbers
    new_numbers = set()

print(sum(numbers))
