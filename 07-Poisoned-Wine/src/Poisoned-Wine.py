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

