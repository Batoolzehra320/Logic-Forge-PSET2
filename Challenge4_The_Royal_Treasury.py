def count_payment_combinations(coins, total_sum):
    # dp[x] = number of ways to make sum x
    dp = [0] * (total_sum + 1)
    # Base case
    dp[0] = 1 #there is only one way to make the sum 0
    # Processing each coin
    for i in coins:
        for curr_sum in range(i, total_sum + 1):
            dp[curr_sum] += dp[curr_sum - i]
    return dp[total_sum]
print(count_payment_combinations([1,2,3],7))
