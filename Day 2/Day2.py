# Advent of Code 2026
# Day 2 - Robot Waypoint Jumping

# Pt 1 Start Time: 11:57 AM
# Pt 1 End Time: 12:11 PM (14min)

# Pt 2 End Time: 12:37 PM (27min)


WAYPOINTS = list("roygbv")

with open("Day 2/Day2_Input.txt") as f:
    program = f.readline().strip()

x = 0 # at red
total_len = 0
waypoint_map = {wp: i for i, wp in enumerate(WAYPOINTS)}

# convert each program to the require step size
for inst in program:
    step_size = (waypoint_map[inst] - x)%6
    if step_size == 0: # instruction is going to next of the same color
        step_size = 6

    # apply step size
    x = (x + step_size)%6

    # count total length
    total_len += step_size

print(f"Total program length is: {total_len}")

# Pt 2 - rearranging the input for the longest possible robot length
    # this is just sorting into blocks of all the same color waypoint
    # my input has no blues thou! so keep that in mind

# count program instruction occuranges
inst_occurances = {wp: program.count(wp) for wp in WAYPOINTS}

pt2_len = 0
x = 0
while True:
    # get next furthest waypoint with uses remaining
    remaining_wps = {k:v for k, v in inst_occurances.items() if v>0}

    if len(remaining_wps) == 0:
        break

    greatest_step = 0
    greatest_wp = ''
    for wp in remaining_wps.keys():
        step_size = (waypoint_map[wp] - x)%6
        if step_size == 0:
            step_size = 6

        if step_size > greatest_step:
            greatest_step = step_size
            greatest_inst = wp

    # move one step of the greatest size, then exhaust all the remaining uses
    pt2_len += greatest_step
    inst_occurances[greatest_inst] -= 1

    pt2_len += inst_occurances[greatest_inst] * 6
    inst_occurances[greatest_inst] = 0

    x = waypoint_map[greatest_inst]
    # repeat until all instructions consumed

print(f"longest possible program using the same instructions is of length : {pt2_len}")
