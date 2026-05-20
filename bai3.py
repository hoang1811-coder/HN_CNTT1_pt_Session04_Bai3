so_hoa_don = int(input("Nhập số lượng hóa đơn: "))

max_hoa_don = 0
min_hoa_don = 0

for i in range(1, so_hoa_don + 1):
    gia_tri = int(input(f"Nhập giá trị hóa đơn {i}: "))

    if i == 1:
        max_hoa_don = gia_tri
        min_hoa_don = gia_tri
    else:
        if gia_tri > max_hoa_don:
            max_hoa_don = gia_tri

        if gia_tri < min_hoa_don:
            min_hoa_don = gia_tri

print("\n===== KẾT QUẢ =====")
print("Hóa đơn lớn nhất:", max_hoa_don, "VND")
print("Hóa đơn nhỏ nhất:", min_hoa_don, "VND")