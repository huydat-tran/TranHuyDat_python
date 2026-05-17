arr = []

n = int(input("Nhập số lượng ký tự: "))

for i in range(n):
    x = input(f"Nhập ký tự thứ {i + 1}: ")
    arr.append(x)

count = 0

for ch in arr:
    if ch.isdigit():
        count += 1

print("Số ký tự số trong mảng là:", count)