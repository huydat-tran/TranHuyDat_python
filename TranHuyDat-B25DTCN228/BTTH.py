arr = []

while True:
    print("\nMENU")
    print("1. Nhập vào mảng")
    print("2. Hiển thị mảng")
    print("3. Thêm phần tử")
    print("4. Sửa phần tử")
    print("5. Xóa phần tử")
    print("6. Thoát")

    choice = int(input("Lựa chọn của bạn: "))

    if choice == 1:
        n = int(input("Nhập số lượng phần tử: "))
        arr = []

        for i in range(n):
            x = int(input(f"Nhập phần tử thứ {i + 1}: "))
            arr.append(x)

    elif choice == 2:
        print("Mảng hiện tại:", arr)

    elif choice == 3:
        x = int(input("Nhập phần tử cần thêm: "))
        arr.append(x)
        print("Mảng sau khi thêm:", arr)

    elif choice == 4:
        pos = int(input("Nhập vị trí cần sửa: "))

        if 0 <= pos < len(arr):
            new_value = int(input("Nhập giá trị mới: "))
            arr[pos] = new_value
            print("Mảng sau khi sửa:", arr)
        else:
            print("Vị trí không hợp lệ!")

    elif choice == 5:
        pos = int(input("Nhập vị trí cần xóa: "))

        if 0 <= pos < len(arr):
            arr.pop(pos)
            print("Mảng sau khi xóa:", arr)
        else:
            print("Vị trí không hợp lệ!")

    # Thoát
    elif choice == 6:
        print("Thoát chương trình!")
        break

    else:
        print("Lựa chọn không hợp lệ!")