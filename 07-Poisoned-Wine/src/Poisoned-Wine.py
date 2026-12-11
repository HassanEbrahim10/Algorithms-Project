BARRELS = 1000
MAX_DAYS = 4
POISON_DELAY = 30


# Step 1: Divide - Recursively divide barrels into groups
def divide_barrels(left, right, group_size, groups):

    # Base Case
    if right - left + 1 <= group_size:
        groups.append((left, right))
        return

    # Divide into two halves
    mid = left + (right - left) // 2

    # Recursive calls
    divide_barrels(left, mid, group_size, groups)
    divide_barrels(mid + 1, right, group_size, groups)


# Step 2: Conquer - Assign testers using Binary Encoding
def conquer_group(schedule, group, group_number, testers):

    start, end = group

    for barrel in range(start, end + 1):
        code = barrel - start + 1

        # Assign testers based on binary representation
        for t in range(testers):
            if code & (1 << t):
                schedule["drinks"][barrel].append(t)

        schedule["day"][barrel] = group_number


# Step 3: Combine - Decode the poisoned barrel
def decode(death_day, group_size):

    group = 0
    code = 0

    for t in range(len(death_day)):

        if death_day[t] != 0:
            current_group = death_day[t] - POISON_DELAY
            if group != 0 and group != current_group:
                return -1

            group = current_group
            code |= (1 << t)

    if group < 1 or code == 0:
        return -1

    barrel = (group - 1) * group_size + code

    if barrel > BARRELS:
        return -1

    return barrel
