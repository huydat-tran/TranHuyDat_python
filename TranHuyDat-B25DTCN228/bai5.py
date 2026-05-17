arr = []

n = int(input("Nhập số lượng phần tử: "))

for i in range(n):
    x = input(f"Nhập phần tử thứ {i + 1}: ")
    arr.append(x)

total = 0

for ch in arr:
    if ch.isdigit():
        total += int(ch)

print("Tổng các ký tự số là:", total)