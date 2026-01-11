import math
def calculate_minimum_speed(piles, k):
    low, high = 1, max(piles)
    answer = high
    while low <= high:
        mid = (low + high) // 2
        # Calculating total hours needed at speed mid
        hours = 0
        for pile in piles:
            hours += math.ceil(pile / mid)
        if hours <= k:
            # Speed is sufficient, try slower
            answer = mid
            high = mid - 1
        else:
            # Speed too slow, go faster
            low = mid + 1
    return answer
print(calculate_minimum_speed([5,10,3],4))