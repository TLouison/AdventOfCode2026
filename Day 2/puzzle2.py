# We know that they are always
# r o y g b v
# 0 1 2 3 4 5
#
# We can use modulo to determine the next location
# Options are either in the current set of roygbv or the next one
#
# Very naive solution would be something like:
# if current_letter is before next letter:
#   move to next letter
# if current_letter is >= next letter:
#   move to next set, then to next letter
#
# Probably some math that can do that for us?
#
# next = ((current_letter >= next_letter) * 6) + (next_letter - current_letter)

puzzle_input = open("input.txt").readline().lower().strip()

letter_map = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}

# It should start on r but then reverse order past that
sorted_input = sorted(
    puzzle_input, key=lambda x: 1000 if x == "r" else letter_map[x], reverse=True
)

steps = 0
current_letter = "r"
for letter in sorted_input:
    letter_val = letter_map[letter]
    current_val = letter_map[current_letter]
    if letter_val > current_val:
        steps += letter_val - current_val
    elif letter_val == current_val:
        steps += 6
    else:
        steps += 6 - current_val + letter_val
    current_letter = letter

print(steps)
