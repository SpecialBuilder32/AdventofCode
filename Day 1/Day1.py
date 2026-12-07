# Advent of Code 2026
# Day 1 - Counting IDs

# Pt 1 Start Time: 11:31 AM
# Pt 1 End Time: 11:45 AM (14min)

# Pt 2 Start Time: 11:48 AM
# Pt 2 Start Time: 11:50 AM (2min)


from math import prod

with open("Day 1/Day1_Input.txt") as f:
    ids = list(map(int, f.readlines()))

# count occurances of each item (using python single-line comprehension golf... for fun ig)
id_counts = {id: ids.count(id) for id in tuple(ids)}

# sort dict by num of occurances
id_counts_sorted = sorted(id_counts.items(), key=lambda f: f[1], reverse=True)

three_most_common_ids = [i[0] for i in id_counts_sorted[0:3]]
print(f"The three most common IDs are {three_most_common_ids}, and the solution is {prod(three_most_common_ids)}")

# PT 2 - least common ids
three_least_common_ids = [i[0] for i in id_counts_sorted[-3:]]
print(f"The three least common IDs are {three_least_common_ids}, and the solution is {prod(three_least_common_ids)}")
