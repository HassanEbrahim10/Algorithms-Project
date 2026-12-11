from functools import lru_cache
from typing import List, Tuple, Dict, Set

Toothpick = Tuple[str, int, int]  


def get_all_squares(n: int) -> List[List[Toothpick]]:
  
    squares: List[List[Toothpick]] = []
    for k in range(1, n + 1):
        for r in range(n - k + 1):
            for c in range(n - k + 1):
                perimeter: List[Toothpick] = []
            
                for dc in range(k):
                    perimeter.append(("H", r, c + dc))
                    perimeter.append(("H", r + k, c + dc))
                
                for dr in range(k):
                    perimeter.append(("V", r + dr, c))
                    perimeter.append(("V", r + dr, c + k))
                squares.append(perimeter)
    return squares


def breakAllSquares(n: int) -> List[Tuple[int, int]]:
  
    if n <= 0:
        return []

    squares = get_all_squares(n)
    num_squares = len(squares)
    full_mask = (1 << num_squares) - 1

    
    tp_to_mask: Dict[Toothpick, int] = {}
    for sq_idx, perimeter in enumerate(squares):
        bit = 1 << sq_idx
        for tp in perimeter:
            tp_to_mask[tp] = tp_to_mask.get(tp, 0) | bit

   
    candidates = sorted(
        tp_to_mask.items(),
        key=lambda item: item[1].bit_count(),
        reverse=True,
    )

    @lru_cache(maxsize=None)
    def dp(unbroken_mask: int) -> Tuple[int, int]:
        """
        Returns (min_toothpicks_needed, chosen_index_in_candidates)
        to break all squares in `unbroken_mask`.
        """
        if unbroken_mask == 0:
            return (0, -1)

        
        first_sq_bit = unbroken_mask & -unbroken_mask

        best_count = float("inf")
        best_choice = -1

        for idx, (tp, cover_mask) in enumerate(candidates):
          
            if cover_mask & first_sq_bit:
                next_mask = unbroken_mask & ~cover_mask
                sub_count, _ = dp(next_mask)
                if 1 + sub_count < best_count:
                    best_count = 1 + sub_count
                    best_choice = idx

        return (int(best_count), best_choice)

    _, _ = dp(full_mask)

  
    removed_toothpicks: List[Tuple[int, int]] = []
    curr_mask = full_mask
    while curr_mask != 0:
        _, choice_idx = dp(curr_mask)
        tp, cover_mask = candidates[choice_idx]
        _, r, c = tp
        removed_toothpicks.append((r, c))
        curr_mask &= ~cover_mask

    return removed_toothpicks
