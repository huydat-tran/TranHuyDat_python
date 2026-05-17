arr = []

n = int(input("Nhập số lượng phần tử: "))

for i in range(n):
    x = int(input(f"Nhập phần tử thứ {i + 1}: "))
    arr.append(x)

max1 = max(arr)
max2 = arr[0]

for num in arr:
    if num > max2 and num != max1:
        max2 = num

print("Số lớn thứ hai trong mảng là:", max2)