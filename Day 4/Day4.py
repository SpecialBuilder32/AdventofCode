# Advent of Code 2026
# Day 4 - Rainbow Barcode chaos

# Pt 1 Start Time: 10:08 PM
# Pt 1 End Time: 11:04 PM (56min)
# Pt 2 End Time: 11:11 PM (7min)


from dataclasses import dataclass
from itertools import zip_longest, batched
from alive_progress import alive_bar

with open("Day 4/Day4_Input.txt") as f:
    barcode_list = [line.strip() for line in f.readlines()]

@dataclass
class barcode_fragement():
    '''quick dataclass for equivalency definition and addition between two segments of a barcode'''
    frag: str

    def compatible(self, other):
        for i, j in zip_longest(self.frag, other.frag, fillvalue='?'):
            if i=='?' or j=='?':
                continue # match is still possible
            elif i != j: # two different elements in the same location
                return False
            elif i==j:
                continue # a match is possible, continue checking the next character
        return True # if we get here we've found a match

    def merge(self, other):
        ret = ''
        for i, j in zip_longest(self.frag, other.frag, fillvalue='?'):
            if i=='?' and j=='?':
                ret += '?'
            elif i=='?':
                ret += j
            elif j=='?' or i==j:
                ret += i
        return barcode_fragement(ret)

    def __str__(self):
        return self.frag

bf = barcode_fragement # alias for fun

def check_barcode(barcode: str, op_bar: alive_bar=None) -> int:
    # start at the shortest fragement and work upward until one is possible - this is the shortest possible fragement/instruction set
    # print(f"checking barcode {barcode}")
    for frag_len in range(1, len(barcode)):
        if op_bar: # update progress bar for pt 2 giant search
            op_bar()
        fragements = batched(barcode, frag_len)
        try:
            a = bf(''.join(next(fragements)))
            # print(a)
            while True:
                b = bf(''.join(next(fragements)))
                # print(b)
                if a.compatible(b):
                    a = a.merge(b)
                    # then continue to checking the next fragement of this size
                    continue
                else:
                    # fragement is too short to reproduce full barcode - some elements collide. Try next size up
                    break
        except StopIteration: # no more batches to retrieve, we've found a valid fragement
            return frag_len
    # barcode must be reproduced in full
    return len(barcode)

total_instructions = 0
with alive_bar(len(barcode_list)) as bar:
    for barcode in barcode_list:
        total_instructions += check_barcode(barcode)
        bar()
        
# Pt 1 solution
print(f"total instructions to reproduce all barcodes: {total_instructions}")

# Pt 2 - checking same input as one giant barcode...
full_barcode = ''.join(barcode_list)
with alive_bar(len(full_barcode)) as bar:
    shortest_instructions = check_barcode(full_barcode, bar)
print(f"total instructions for the full mega-barcode: {shortest_instructions}")
