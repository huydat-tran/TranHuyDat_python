arr = []

n = int(input("Nhập số phần tử của mảng: "))

for i in range(n):
    x = int(input(f"Nhập phần tử thứ {i + 1}: "))
    arr.append(x)

count = 0

for num in arr:
    if num < 0:
        count += 1

print("Số lượng số nguyên âm trong mảng là:", count)