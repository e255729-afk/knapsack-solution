# 品物の容量
weights = [4, 8, 3, 5, 9, 2, 3, 1, 5, 2, 4, 2, 7, 10, 3, 13, 11, 8]

# 品物の値段
values = [6, 12, 4, 3, 7, 1, 3, 2, 7, 3, 4, 2, 10, 13, 5, 16, 14, 9]

capacity = 45
n = len(weights)

max_value = 0
best_combination = []

# 2^18通りをすべて調べる
for mask in range(1 << n):
    total_weight = 0
    total_value = 0
    selected = []

    for i in range(n):
        if mask & (1 << i):
            total_weight += weights[i]
            total_value += values[i]
            selected.append(i + 1)  # 品物番号（1～18）

    if total_weight <= capacity and total_value > max_value:
        max_value = total_value
        best_combination = selected
        best_weight = total_weight

# 結果表示
print("最適な品物:", best_combination)
print("合計容量:", best_weight)
print("合計値段:", max_value)