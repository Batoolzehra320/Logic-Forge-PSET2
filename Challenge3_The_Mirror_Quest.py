def find_longest_mirror_length(s):
    n = len(s)
    dp = [[0] * n for _ in range(n)]
    # Base case
    for i in range(n):
        dp[i][i] = 1
    # Building substrings
    for length in range(2,n+1):
        for i in range(n-length+1):
            j = i+length-1
            if s[i]==s[j]:  #checking out if first and last character are same or not
                dp[i][j] = 2+dp[i+1][j-1]#if they are same adding 2
            else:#if they are not so we are creating the choice
                dp[i][j] = max(dp[i+1][j],dp[i][j-1])
    return dp[0][n-1]
print(find_longest_mirror_length("bbabcbcab"))