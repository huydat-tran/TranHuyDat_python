arr = []

n = int(input("Nhập số lượng phần tử: "))

for i in range(n):
    x = int(input(f"Nhập phần tử thứ {i + 1}: "))
    arr.append(x)

count = 0

for num in arr:
    if num >= 10:
        print(num, end=" ")
        count += 1

if count == 0:
    print("Không có số nào lớn hơn hoặc bằng 10")