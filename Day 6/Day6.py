# Advent of Code 2026
# Day 6 - Tangled light grid

# Pt 1 Start Time: 3:41 PM
# pause 4:07 PM - 7:18 PM
# pause 8:01 PM - 



network = {} # {light_id: {connected_nodes}}
with open("Day 6/Day6_Input.txt") as f:
    for line in f.readlines():
        # form network from input
        node, conns = line.split("-")
        n = int(node)
        conns = list(map(int, conns.strip().split(",")))

        network.setdefault(n, set()).update(conns)

        # and the reverse for each connected node
        for c in conns:
            network.setdefault(c, set()).add(n)

lens = dict()
for l in [len(v) for v in network.values()]:
    lens[l] = lens.get(l, 0) + 1
print(lens)
# print(len(network))

# to find the center of the network, we can start at a corner a peel away the outer ring (those with less connections) 
    # until only one node remains

# locate a corner
for node, neighbors in network.items():
    if len(neighbors) == 2:
        corner_node = node

curr_node = corner_node
# from the current node, find the next edge-lying neighbor
while len(network) > 1:
    for neighbor in network[curr_node]:
        if neighbor == curr_node:
            continue
        if len(network[neighbor]) < 4:
            # this is an edge node

            # now remove curr_node from the network
            for n in network[curr_node]: # update neighbors lists
                network[n].remove(curr_node)
            del network[curr_node] # then delete from network

            curr_node = neighbor # update pointer
            if len(network) < 15:
                breakpoint()
            break
    else:
        print("errro!")
        break

center_node = list(network.keys())[0]
print(f"Center node is {center_node}")
