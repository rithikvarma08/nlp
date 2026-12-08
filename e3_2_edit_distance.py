def edit_distance(s1, s2):
    m = len(s1)
    n = len(s2)

    # Create a table with (m+1) rows and (n+1) columns, filled with 0
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    # First column: converting s1[:i] to empty string needs i deletions
    for i in range(m + 1):
        dp[i][0] = i
    # First row: converting empty string to s2[:j] needs j insertions
    for j in range(n + 1):
        dp[0][j] = j

    # Fill the rest of the table
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if s1[i - 1] == s2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1]          # same letter, no cost
            else:
                dp[i][j] = 1 + min(dp[i - 1][j],      # delete
                                   dp[i][j - 1],      # insert
                                   dp[i - 1][j - 1])  # replace
    return dp[m][n]


s1 = input("Enter first string: ")
s2 = input("Enter second string: ")
print("Edit Distance =", edit_distance(s1, s2))
