# Advent of Code 2026
# Day 5 - Strange Microwave Buttons

# Pt 1 Start Time: 12:36 PM
# Pt 1 End Time: 1:21 PM (45min)
# Pt 2 Start Time: 2:49 PM
# Pt 2 End Time: 3:21 PM (32min)


import re
from itertools import product
from alive_progress import alive_bar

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

print(f"Sum of possible numbers on the microwave from 3 buttons is : {sum(values)}")


# Pt 2 - getting a list of all possible 4 digit outputs will require a tree search! 
    # we'll start with BFS and see if it is too memory hungry. Hopefully only 9999 possibilities makes this more limited
all_values = set()
frontier = {0} # of currently tried button press outcomes
with alive_bar() as bar:
    while True:
        new_frontier = set()
        for button, val in product(buttons, frontier):
            # expand the frontier for each existing element by applying each button to it
            new_val = button(val)
            if new_val <= 9999: # has more than 4 digits, operation is skipped
                new_frontier.add(new_val)

        # if any of the frontier values have already been reached by an earlier sequence, we've already expanded its neighbors and can skip it moving forward
        new_frontier -= all_values

        # all achieved values add to total set
        all_values |= new_frontier

        # update frontier to new set
        frontier = new_frontier

        # if we've exhausted the frontier, we're done!
        if len(frontier) == 0:
            break

        bar()

print(f"Summ of all possible 4 digit numbers from ANY buttons is : {sum(all_values)}")
