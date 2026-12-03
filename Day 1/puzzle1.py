from collections import Counter
from math import prod

puzzle_input = open("input.txt").readlines()
puzzle_input = [int(x) for x in puzzle_input]

count = Counter(puzzle_input)
count = sorted(count.keys(), key=lambda x: count[x], reverse=True)
print(prod(count[:3]))
