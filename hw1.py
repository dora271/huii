# 輸入 2 個整數
num1 = int(input("請輸入第一個整數: "))
num2 = int(input("請輸入第二個整數: "))

# 確保從小到大
start, end = min(num1, num2), max(num1, num2)

multiples = []
total_sum = 0

# 找出 17 的倍數
for i in range(start, end + 1):
if i % 17 == 0:
multiples.append(i)
total_sum += i

# 輸出結果
print(f"17的倍數: {multiples}")
print(f"總和: {total_sum}")
