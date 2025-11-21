def kiem_tra_chia_het_cho_5():
    
    chuoi_dau_vao = input("Nhập chuỗi các số nhị phân 4 chữ số (phân cách bằng dấu phẩy, ví dụ: 0100,0011,1010,1001): ")

    danh_sach_so_nhi_phan = [so.strip() for so in chuoi_dau_vao.split(',')]

    ket_qua = []

    for so_nhi_phan in danh_sach_so_nhi_phan:
        if len(so_nhi_phan) != 4 or not all(c in '01' for c in so_nhi_phan):
            continue
        
       
        so_thap_phan = int(so_nhi_phan, 2)
        
        if so_thap_phan % 5 == 0:
            ket_qua.append(so_nhi_phan)

    print("\nCác số nhị phân chia hết cho 5:")
    print(','.join(ket_qua))

kiem_tra_chia_het_cho_5()