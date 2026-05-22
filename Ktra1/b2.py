mat_khau_dung = "123456"
so_lan_sai = 0

while so_lan_sai < 3:
    mat_khau_nhap = input("Nhap mat khau: ")

    if mat_khau_nhap == mat_khau_dung:
        print("Dang nhap thanh cong!")
        break
    else:
        so_lan_sai += 1

        if so_lan_sai < 3:
            print("Mat khau sai, vui long nhap lai!")

if so_lan_sai == 3:
    print("Tai khoan da bi khoa!")