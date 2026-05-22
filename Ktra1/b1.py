don_gia = float(input("Nhập đơn giá của một sản phẩm : "))
so_luong = float(input("Nhập số lượng sản phẩm : "))

tong_tien = don_gia * so_luong

if tong_tien >= 1000000:
    thanh_toan = tong_tien * 0.9   #giảm 10%
else:
    thanh_toan = tong_tien

print("So tien khach phai thanh toan:", thanh_toan)