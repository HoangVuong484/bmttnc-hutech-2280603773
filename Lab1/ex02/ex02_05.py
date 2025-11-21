so_gio_lam = float(input("Nhap so gio lam viec moi tuan: "))
luong_moi_gio = float(input("Nhap thu lao moi gio lam tieu chuan: "))
gio_tieu_chuan = 44
gio_vuot_chuan = max   (0, so_gio_lam - gio_tieu_chuan)
thuc_linh = (gio_tieu_chuan * luong_moi_gio) + (gio_vuot_chuan * luong_moi_gio * 1.5)
print("So tien thuc linh hang tuan la: ", thuc_linh)