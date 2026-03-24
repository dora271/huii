num1 = int(input("請輸入第一個整數: "))
num2 = int(input("請輸入第二個整數: "))

start = min(num1, num2)
end = max(num1, num2)

multiples = []
total_sum = 0

for i in range(start, end + 1):
    if i % 17 == 0:
        multiples.append(i)
        total_sum += i

print(f"17的倍數有: {multiples}")
print(f"總和 (Sum) 為: {total_sum}")
