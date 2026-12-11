# Task [7]: Poisoned Wine

## 1. Task Information

One of 1,000 wine barrels is poisoned. Any amount of the poison causes death exactly 30 days after tasting. A king has a feast in five weeks and may use ten testers. Determine whether he can identify the barrel in time, and whether eight testers would also suffice. Construct testing plans that allow the poisoned barrel to be identified.

![Task Image](Task-7.png)

- **Required Function Signature:**
  designWineTests(testers: int) -> (possible: bool, schedule, decoder)
- **Required Algorithmic Technique:** Divide and Conquer

## 2. Problem Description

- There are **1,000 wine barrels**.
- Exactly **one barrel is poisoned**.
- Any tester who drinks even a tiny amount of poisoned wine will die.
- Death occurs exactly **30 days after tasting**.
- The king has a feast in **5 weeks (35 days)**.
- The king can use **10 testers**.
- We need to determine:

      1. Can 10 testers identify the poisoned barrel?
      2. Can 8 testers identify it?
      3. How can we construct a testing plan?
   
**Important:** We have only 35 days, but death takes 30 days. Therefore, we can perform the tests and observe the results before the feast.

### Required function:
- designWineTests(testers: int) -> (possible: bool, schedule, decoder)

## 3. Assumptions
### Testing in One Day
- Each tester has two possible outcomes: Dead (1) or Alive (0).
- The minimum number of testers required to identify a poisoned barrel among m barrels is:

      → n = ⌈ log₂(m + 1) ⌉

  (The +1 is because code 0 cannot be used: if a barrel had code 0, nobody would drink from it, nobody would die, and we could not identify it.)

- For our case, m = 1000:

      → n = ⌈ log₂(1001) ⌉ = 10

→ Therefore, **10 testers are the minimum required** to identify the poisoned barrel.

### Using 8 Testers and Multiple Testing Days

**1. Why Are 8 Testers Not Enough for One Day?**

Using Binary Encoding, each tester has two possible outcomes:

- Alive = 0
- Dead = 1

Therefore, 8 testers can produce 2⁸ = 256 patterns, but the pattern "all alive" (code 0) cannot be used for a barrel, so they can distinguish:

      → 2⁸ − 1 = 255 barrels

Since we have 1,000 barrels:

      → 255 < 1000

So, 8 testers are not sufficient to test all 1,000 barrels in a single day.

**2. Divide: Split the Barrels into Groups**

Since the poison takes exactly 30 days to show its effect, and the party is scheduled for Day 35, the result must appear **before** the party, so we can perform tests during the first 4 days (Day 1 to Day 4, deaths on Day 31 to Day 34).

Each day can handle at most 255 barrels, so we need:

      → ⌈ 1000 / 255 ⌉ = 4 days

We divide the 1,000 barrels into 4 groups:
- Group 1: 250 barrels
- Group 2: 250 barrels
- Group 3: 250 barrels
- Group 4: 250 barrels

Each group uses codes **1 to 250** (all ≤ 255, and code 0 is never used).

**3. Testing Schedule**

We use the same 8 testers to test one group each day. This is safe because only one barrel is poisoned, so only the testers who drank from it die, and they all die on the same day.

| Testing Day | Group | Expected Death Day |
|---|---|---|
| Day 1 | Group 1 | Day 31 |
| Day 2 | Group 2 | Day 32 |
| Day 3 | Group 3 | Day 33 |
| Day 4 | Group 4 | Day 34 |

Each group is tested independently using Binary Encoding: tester 7 drinks from the upper half of the code range, then each half is split again by tester 6, and so on down to tester 0.

**4. Conquer: Identify the Poisoned Barrel**

After testing, we use two pieces of information:

**First: Death Timing**

The day on which the testers die identifies the group containing the poisoned barrel.

**Second: Binary Pattern**

The pattern of dead and alive testers identifies the exact poisoned barrel within that group (tester i dead → bit i = 1).

      barrel = (group − 1) × 250 + code

Example: testers 0, 2 and 7 die on Day 33

      → Group 3, code = 1 + 4 + 128 = 133
      → barrel = (3 − 1) × 250 + 133 = 633

Since every code is at least 1, at least one tester always dies, so the result is never ambiguous.

**5. Final Result**

By dividing the barrels into 4 groups and testing one group each day, we can identify the poisoned barrel using only 8 testers.

- Total Testing Days: 4
- Number of Testers: 8
- Total Barrels: 1,000
- Final Result: Day 34
- Party Date: Day 35

**Conclusion:** We successfully identify the poisoned barrel one day before the party.

## 4. Algorithm Explanation
### General pattern:
- **Divide**: Break the original problem into smaller subproblems.
- **Conquer**: Solve each smaller problem, usually using recursion or a direct solution (base case).
- **Combine**: Combine the results of the smaller problems to get the final answer.
- Stop at a simple **base case**.

### Steps:
- **Divide**: Divide the 1000 barrels into smaller groups, where each group contains at most the calculated group size.
- **Conquer**: Assign testers to each barrel using its binary representation. A tester drinks from a barrel if the corresponding binary bit is 1. Each group is assigned a different testing day.
- **Combine**: Use the testers' death results to reconstruct the binary code and identify the poisoned barrel using the Decoder function.
- **Verify**: Simulate testing all 1000 barrels to check whether the Decoder correctly identifies each poisoned barrel.

Final Output:
- possible: Indicates whether the testing plan is possible.
- schedule: Contains the testing days and tester assignments.
- decoder: A function used to identify the poisoned barrel from the test results.

## 5. Test Cases

At least **three test cases** must be provided to demonstrate the correctness of the solution.
| Test Case | Input (Testers) | Possible | Group Size / Days | Death Day | Tester Results (T0 → Tn) | Poisoned Barrel |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| TC1 | `8` | Yes | 250 / 4 days | 2 | `0 1 1 1 0 0 0 0` | `264` |
| TC2 | `10` | Yes | 1000 / 1 day | 1 | `1 0 1 1 1 0 0 1 0 0` | `157` |
| TC3 | `5` | No | — | — | — | — |
| TC4 | `9` | Yes | 500 / 2 days | 1 | `0 1 0 1 0 0 1 1 0` | `202` |


### Test Case 1:
<img src="./Test%20Cases/Case-1.png" alt="Case-1" width="500">

### Test Case 2:
<img src="./Test%20Cases/Case-2.png" alt="Case-2" width="500">

### Test Case 3:
<img src="./Test%20Cases/Case-3.png" alt="Case-3" width="500">

### Test Case 4:
<img src="./Test%20Cases/Case-4.png" alt="Case-4" width="500">



## 6. Complexity Analysis

### Time Complexity

- **Complexity:** (O(n²))
- **Analysis:** [Explain how the time complexity is derived. Identify the main operations and how their execution depends on the input size.]
  
![Time Complexity](./Time_Complexity_Analysis.png)

### Space Complexity: 

- **Complexity:** (O(n))
- **Analysis:** [Explain the additional memory required by the algorithm and how it depends on the input size.]
  
![Space Complexity](./Space_Complexity_Analysis.png)
