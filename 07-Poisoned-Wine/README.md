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
- We have 1,000 wine barrels and n testers.
- Each tester has two possible outcomes: Dead (1) or Alive (0).
- The minimum number of testers required to identify a poisoned barrel among m barrels is:

      → n = ⌈ log₂(m) ⌉
  
- For our case, m = 1000:

      → n = ⌈ log₂(1000) ⌉ = 10
  
→ Therefore, **10 testers are the minimum required** to identify the poisoned barrel.


## 4. Algorithm Explanation

1. Look at the available choices.
2. Select the leftmost available Heads-up coin at each step.
3. After selecting a coin, the algorithm removes it and flips its remaining original neighbors. 
4. Update the current state.
5. Repeat until all coins are removed or no removable coin remains.

This choice is safe because all coins before the leftmost Heads-up coin are Tails. Their removal depends on flipping them through the removal of neighboring coins, so the leftmost Heads-up coin can be selected first without losing a valid removal sequence.

## 5. Test Cases

At least **three test cases** must be provided to demonstrate the correctness of the solution.
| Test Case | Input (n, Coins) | Possible | Removal Sequence |
|:---:|:---:|:---:|:---:|
| TC1 | `1, [H]` | Yes | `0` |
| TC2 | `3, [H H H]` | Yes | `0 2 1` |
| TC3 | `4, [T T T T]` | No | — |
| TC4 | `4, [H H H H]` | No | — |
| TC5 | `5, [H T H T H]` | Yes | `0 1 4 3 2` |
| TC6 | `6, [T H H T H H]` | No | — |

### Test Case 1:
<img src="./Test%20Cases/Test-Case-1.png" alt="Test Case 1" width="300">

### Test Case 2:
<img src="./Test%20Cases/Test-Case-2.png" alt="Test Case 2" width="300">

### Test Case 3:
<img src="./Test%20Cases/Test-Case-3.png" alt="Test Case 3" width="300">

### Test Case 4:
<img src="./Test%20Cases/Test-Case-4.png" alt="Test Case 4" width="300">

### Test Case 5:
<img src="./Test%20Cases/Test-Case-5.png" alt="Test Case 5" width="300">

### Test Case 6:
<img src="./Test%20Cases/Test-Case-6.png" alt="Test Case 6" width="300">


## 6. Complexity Analysis

### Time Complexity

- **Complexity:** (O(n²))
- **Analysis:** [Explain how the time complexity is derived. Identify the main operations and how their execution depends on the input size.]
![Time Complexity](./Time%20Complexity%20Analysis.png)

### Space Complexity: 

- **Complexity:** (O(n))
- **Analysis:** [Explain the additional memory required by the algorithm and how it depends on the input size.]
![Space Complexity](./Space%20Complexity%20Analysis.png)
