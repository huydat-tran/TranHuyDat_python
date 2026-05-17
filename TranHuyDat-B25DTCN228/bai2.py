arr = []

for i in range(10):
    x = int(input(f"Nhập phần tử thứ {i + 1}: "))
    arr.append(x)

max_value = arr[0]
max_pos = 0

for i in range(1, len(arr)):
    if arr[i] > max_value:
        max_value = arr[i]
        max_pos = i

print("Phần tử lớn nhất là:", max_value)
print("Vị trí của phần tử lớn nhất là:", max_pos)