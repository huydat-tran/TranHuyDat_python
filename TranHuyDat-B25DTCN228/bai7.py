arr = []

# Nhập số lượng phần tử
n = int(input("Nhập số lượng phần tử: "))

# Nhập các phần tử
for i in range(n):
    x = int(input(f"Nhập phần tử thứ {i + 1}: "))
    arr.append(x)

# Kiểm tra dãy Fibonacci
check = True

for i in range(2, n):
    if arr[i] != arr[i - 1] + arr[i - 2]:
        check = False
        break

# Hiển thị kết quả
if check:
    print("Đây là dãy Fibonacci")
else:
    print("Đây không phải dãy Fibonacci")