def thong_ke_chi_tieu_theo_nhom(danh_sach):
    print("\n--- THỐNG KÊ CHI TIÊU THEO NHÓM ---")

    tong_theo_nhom = {
        "Ăn uống": 0.0,
        "Mua sắm": 0.0,
        "Đi lại": 0.0,
        "Học tập": 0.0,
        "Giải trí": 0.0,
    }

    co_giao_dich_chi = False
    for gd in danh_sach:
        if gd.get("loai") == "Chi":
            co_giao_dich_chi = True
            nhom = gd.get("nhom", "Khác")
            tong_theo_nhom[nhom] = tong_theo_nhom.get(nhom, 0.0) + float(gd.get("so_tien", 0.0))

    if not co_giao_dich_chi:
        print("Chưa có khoản chi tiêu nào để thống kê.")
        return tong_theo_nhom

    for nhom, tong_tien in tong_theo_nhom.items():
        if tong_tien > 0:
            print(f"- {nhom:<12}: {float(tong_tien):,.0f} VND")

    return tong_theo_nhom


def thong_ke_thu_nhap_theo_nhom(danh_sach):
    print("\n--- THỐNG KÊ THU NHẬP THEO NHÓM ---")

    tong_theo_nhom = {
        "Thu nhập cố định": 0.0,
        "Thu nhập không cố định": 0.0,
    }

    co_giao_dich_thu = False
    for gd in danh_sach:
        if gd.get("loai") == "Thu":
            co_giao_dich_thu = True
            nhom = gd.get("nhom", "Khác")
            tong_theo_nhom[nhom] = tong_theo_nhom.get(nhom, 0.0) + float(gd.get("so_tien", 0.0))

    if not co_giao_dich_thu:
        print("Chưa có khoản thu nhập nào để thống kê.")
        return tong_theo_nhom

    for nhom, tong_tien in tong_theo_nhom.items():
        if tong_tien > 0:
            print(f"- {nhom:<24}: {float(tong_tien):,.0f} VND")

    return tong_theo_nhom


def canh_bao_ngan_sach(danh_sach, han_muc: float):
    print("\n--- KIỂM TRA CẢNH BÁO NGÂN SÁCH ---")
    if han_muc <= 0:
        print("Hạn mức ngân sách không hợp lệ (phải lớn hơn 0).")
        return

    tong_chi = sum(
        float(gd.get("so_tien", 0.0)) for gd in danh_sach if gd.get("loai") == "Chi"
    )
    ty_le = (tong_chi / han_muc) * 100

    print(f"Hạn mức ngân sách : {float(han_muc):,.0f} VND")
    print(f"Tổng chi hiện tại : {float(tong_chi):,.0f} VND ({ty_le:.1f}%)")

    if tong_chi > han_muc:
        vuot_muc = tong_chi - han_muc
        print(f"CẢNH BÁO: Bạn đã chi vượt ngân sách {float(vuot_muc):,.0f} VND!")
    elif tong_chi >= han_muc * 0.8:
        con_lai = han_muc - tong_chi
        print(
            f"LƯU Ý: Bạn đã dùng {ty_le:.1f}% ngân sách (chỉ còn {float(con_lai):,.0f} VND)."
        )
    else:
        con_lai = han_muc - tong_chi
        print(f"Ngân sách còn lại {float(con_lai):,.0f} VND.")