def can_balance_scales(arr):
    total = sum(arr)
    print(total)
    if total % 2 != 0:
        return False
    target = total // 2
    dp = [False] * (target + 1) # dp[x] = True if a subset sums to x
    dp[0] = True
    for stone in arr:
        for w in range(target,stone-1,-1):
            dp[w] = dp[w] or dp[w - stone]
    return dp[target]
print(can_balance_scales([1,12,13,5,5]))