def glm(s, k):
    n = len(s); i = 0; ans = 0
    while i < n - 1:
        far_dot = -1; far_hash = -1; j = i + 1; end = min(i + k, n - 1)
        while j <= end:
            if s[j] == '.': far_dot = j
            else: far_hash = j
            j += 1
        if far_dot != -1: i = far_dot
        else: i = far_hash; ans += 1
    return ans
