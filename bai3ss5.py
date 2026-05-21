rooms = int(input("Nhập số lượng phòng học: "))

if rooms <= 0:
    print("Số lượng phòng học không hợp lệ")
else:
    for i in range(rooms):
        rows = int(input(f"\nNhập số hàng ghế của phòng {i+1}: "))
        cols = int(input(f"Nhập số ghế mỗi hàng của phòng {i+1}: "))

        if rows <= 0 or cols <= 0:
            print("Dữ liệu phòng học không hợp lệ. Bỏ qua phòng này")
            continue

        if rows > 10 or cols > 10:
            print("Phòng quá lớn. Dừng nhập dữ liệu")
            break

        print(f"\nSơ đồ phòng {i+1}:")
        for r in range(rows):
            for c in range(cols):
                print("*", end="")
            print()
