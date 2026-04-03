
def distance(s, t):
    inf = float("inf")

    s_l = len(s) + 1
    t_l = len(t) + 1

    dp = [[inf] * s_l for _ in range(t_l)]

    dp[0] = [i for i in range(s_l)]

    for j in range(t_l):
        dp[j][0] = j

    for i in range(1, t_l):
        for j in range(1, s_l):
            left = dp[i][j-1] + 1
            upp = dp[i-1][j] + 1
            if s[j-1] == t[i-1]:
                left_upp = dp[i-1][j-1]
            else:
                left_upp = dp[i-1][j-1] + 1
            
            dp[i][j] = min(left, upp, left_upp)
    
    return dp[t_l-1][s_l-1]

def ratio(s, t):
    d = distance(s, t)
#    return ((len(s) + len(t) - d) / (len(s) + len(t)))
    return 1 - (d / (len(s) + len(t)))
