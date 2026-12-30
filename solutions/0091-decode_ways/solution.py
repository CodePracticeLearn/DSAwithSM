def num_decodings(s):
    n = len(s)
    dp = {n: 1}

    for i in range(n - 1, -1, -1):
        if s[i] == '0':
            dp[i] = 0
        else:
            dp[i] = dp[i + 1]
        if (i + 1 < n and
                (s[i] == '1' or (s[i] == '2' and s[i + 1] in '0123456'))):
            dp[i] += dp[i + 2] if i + 2 <= n else 1
    return dp[0]
