import time

weights = [4,8,3,5,9,2,3,1,5,2,4,2,7,10,3,13,11,8]
values  = [6,12,4,3,7,1,3,2,7,3,4,2,10,13,5,16,14,9]

capacity = 45
n = len(weights)

start = time.perf_counter()

# DPテーブル
dp = [[0]*(capacity+1) for _ in range(n+1)]

for i in range(1, n+1):
    w = weights[i-1]
    v = values[i-1]

    for c in range(capacity+1):
        if w <= c:
            dp[i][c] = max(dp[i-1][c],
                           dp[i-1][c-w] + v)
        else:
            dp[i][c] = dp[i-1][c]

# 選ばれた品物を復元
selected = []
c = capacity

for i in range(n, 0, -1):
    if dp[i][c] != dp[i-1][c]:
        selected.append(i)
        c -= weights[i-1]

selected.reverse()

end = time.perf_counter()

print("動的計画法")
print("最大価値 =", dp[n][capacity])
print("選ばれた品物 =", selected)
print("処理時間 =", end - start, "秒")