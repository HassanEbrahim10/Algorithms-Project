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

def design_wine_tests(testers):

    # Check valid input
    if testers <= 0:
        return False, None, None

    # Calculate testing capacity
    capacity = (1 << testers) - 1

    # Calculate required testing days
    days_needed = (BARRELS + capacity - 1) // capacity

    # Check possibility
    if days_needed > MAX_DAYS:
        return False, None, None

    # Calculate maximum group size
    group_size = (BARRELS + days_needed - 1) // days_needed

    # Initialize schedule
    schedule = {
        "group_size": group_size,
        "day": [0] * (BARRELS + 1),
        "drinks": [[] for _ in range(BARRELS + 1)]
    }

    # Divide
    groups = []
    divide_barrels(1, BARRELS, group_size, groups)

    # Conquer
    for i, group in enumerate(groups):
        conquer_group(schedule, group, i + 1, testers)

    return True, schedule, decode

def main():

    testers = int(input("Enter number of testers: "))
    possible, schedule, decoder = design_wine_tests(testers)

    # Output 1: Possible
    print("\\nPossible =", possible)

    if not possible:
        print("Testing is not possible within 4 days.")
        return

    # Output 2: Schedule
    print("\\n========== SCHEDULE ==========")
    print("Group Size =", schedule["group_size"])

    header = "Barrel | Group | Binary Code | "
    header += " ".join(f"T{t}" for t in range(testers))

    print(header)
    print("-" * len(header))

    for p in range(1, BARRELS + 1):

        group = schedule["day"][p]
        code = p - ((group - 1) * schedule["group_size"])
        binary = format(code, f"0{testers}b")

        tester_values = [
            " 1" if t in schedule["drinks"][p] else " 0"
            for t in range(testers)
        ]

        print(
            f"{p:6} | {group:5} | {binary:11} | "
            + " ".join(tester_values)
        )

    # Output 3: Decoder
    print("\\n========== DECODER ==========")

    print("Select death day:")

    for d in range(1, MAX_DAYS + 1):
        print(f"{d}. Day {d}")

    death_group = int(input("Enter death day (1-4): "))

    if death_group < 1 or death_group > MAX_DAYS:
        print("Invalid day!")
        return

    # Enter testers' results
    print("\\nEnter tester results:")
    print("1 = Died on this day")
    print("0 = Did not die on this day")

    death_day = []

    for t in range(testers):

        result = int(input(f"Tester T{t}: "))

        if result not in (0, 1):
            print("Invalid input! Enter 0 or 1.")
            return

        if result == 1:
            death_day.append(death_group + POISON_DELAY)
        else:
            death_day.append(0)

    # Decode poisoned barrel
    result = decoder(death_day, schedule["group_size"])

    if result == -1:
        print("\\nInvalid results or poisoned barrel could not be identified.")
    else:
        print("\\nPoisoned Barrel =", result)


if __name__ == "__main__":
    main()
