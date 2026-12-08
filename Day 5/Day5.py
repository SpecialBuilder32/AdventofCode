# Advent of Code 2026
# Day 5 - Strange Microwave Buttons

# Pt 1 Start Time: 12:36 PM
# Pt 1 End Time: 1:21 PM (45min)


import re
from itertools import product

# input_string = "[9] [*9] [/2] [1->9] [oct] [bksp]" # test input
input_string = "[6] [bksp] [*8] [9] [1->9] [0->4] [/3] [*9] [oct]" # actual input

# parse input to available buttons
buttons = []
for button in re.finditer(r'\[(.+?)\]', input_string):
    # check for numeral, multiplication or division
    if (res:=re.search(r'^([\*\/]?)(\d)$', button.group(1))):
        inst, x = res.groups()
        match inst:
            case "":
                buttons.append(lambda inp, x=int(x): inp*10 + x)
            case "*":
                buttons.append(lambda inp, x=int(x): inp*x)
            case "/":
                buttons.append(lambda inp, x=int(x): inp//x)
            case _:
                pass
    elif (res:=re.search(r'^(\d)->(\d)$', button.group(1))): # check for numeral replacement button
        x, y = res.groups()
        buttons.append(lambda inp, x=x, y=y: int(str(inp).replace(str(x), str(y))))
    elif (res:=re.search(r'(oct|bksp)', button.group(1))):
        inst, = res.groups()
        match inst:
            case "oct":
                buttons.append(lambda inp: int(oct(inp)[2:]))
            case "bksp":
                buttons.append(lambda inp: inp//10)
            case _:
                pass
    else:
        raise ValueError

# test cases for test input
# print(buttons[0](123))
# print(buttons[2](118))
# print(buttons[3](101))
# print(buttons[4](123))
# print(buttons[4](173))
# print(buttons[5](26))

# loop through all button combos and find 3-length values
values = set()
for f1, f2, f3 in product(buttons, repeat=3):
    values.add(f3(f2(f1(0))))

print(f"Sum of possible numbers on the microwave is : {sum(values)}")
