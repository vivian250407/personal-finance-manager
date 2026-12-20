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

def lay_danh_sach_thang_nam(danh_sach: list) -> list[str]:
    """Lấy danh sách các tháng/năm (MM/YYYY) duy nhất có trong dữ liệu, mới nhất lên đầu."""
    tap_thang = set()
    for gd in danh_sach:
        ngay_str = gd["ngay"] if isinstance(gd, dict) else gd[1]
        if isinstance(ngay_str, str) and len(ngay_str) >= 10:
            # Định dạng ngày: dd/mm/yyyy -> lấy mm/yyyy
            tap_thang.add(ngay_str[3:10])
    return sorted(tap_thang, key=lambda x: (x[3:7], x[0:2]), reverse=True)


def tong_ket_va_danh_gia_thang(danh_sach: list, thang_nam: str, ngan_sach: float) -> dict:
    """Tổng hợp số liệu thu/chi và đưa ra đánh giá tổng quan cho 1 tháng (MM/YYYY)."""
    tong_thu = 0.0
    thu_co_dinh = 0.0
    thu_khong_co_dinh = 0.0
    tong_chi = 0.0
    chi_theo_nhom: dict[str, float] = {}
    so_giao_dich = 0

    for gd in danh_sach:
        if isinstance(gd, dict):
            ngay_str = str(gd.get("ngay", ""))
            loai = gd.get("loai", "")
            nhom = gd.get("nhom", "Khác")
            so_tien = float(gd.get("so_tien", 0.0))
        else:
            ngay_str = str(gd[1])
            loai = gd[2]
            nhom = gd[3]
            so_tien = float(gd[4])

        if len(ngay_str) >= 10 and ngay_str[3:10] == thang_nam:
            so_giao_dich += 1
            if loai == "Thu":
                tong_thu += so_tien
                if nhom == "Thu nhập cố định":
                    thu_co_dinh += so_tien
                else:
                    thu_khong_co_dinh += so_tien
            elif loai == "Chi":
                tong_chi += so_tien
                chi_theo_nhom[nhom] = chi_theo_nhom.get(nhom, 0.0) + so_tien

    chenh_lech = tong_thu - tong_chi
    phan_tram_ns = (tong_chi / ngan_sach * 100) if ngan_sach > 0 else 0.0

    # Tìm nhóm chi tiêu nhiều nhất
    nhom_chi_nhieu_nhat = ""
    tien_chi_nhieu_nhat = 0.0
    ty_le_nhom_max = 0.0
    if chi_theo_nhom:
        nhom_chi_nhieu_nhat = max(chi_theo_nhom, key=chi_theo_nhom.get)
        tien_chi_nhieu_nhat = chi_theo_nhom[nhom_chi_nhieu_nhat]
        ty_le_nhom_max = (tien_chi_nhieu_nhat / tong_chi * 100) if tong_chi > 0 else 0.0

    # Tạo đánh giá tự động
    nhan_xet = []
    if ngan_sach > 0:
        if phan_tram_ns > 100:
            vuot = tong_chi - ngan_sach
            nhan_xet.append(
                f"Cảnh báo: Tháng {thang_nam} bạn đã chi vượt ngân sách {vuot:,.0f} VND "
                f"({phan_tram_ns:.1f}% ngân sách)."
            )
            muc_do = "error"
        elif phan_tram_ns >= 80:
            nhan_xet.append(
                f"Lưu ý: Bạn đã sử dụng {phan_tram_ns:.1f}% ngân sách tháng {thang_nam}. "
                "Hãy cân nhắc hạn chế các khoản chi không thiết yếu."
            )
            muc_do = "warning"
        else:
            con_lai = ngan_sach - tong_chi
            nhan_xet.append(
                f"Tốt: Bạn kiểm soát chi tiêu hiệu quả ({phan_tram_ns:.1f}% ngân sách), "
                f"còn dư {con_lai:,.0f} VND so với hạn mức."
            )
            muc_do = "success"
    else:
        muc_do = "info"

    if nhom_chi_nhieu_nhat:
        nhan_xet.append(
            f"Nhóm chi lớn nhất là '{nhom_chi_nhieu_nhat}' "
            f"({tien_chi_nhieu_nhat:,.0f} VND - chiếm {ty_le_nhom_max:.1f}% tổng chi)."
        )

    if tong_thu > 0:
        ty_le_tiet_kiem = chenh_lech / tong_thu * 100
        if ty_le_tiet_kiem >= 20:
            nhan_xet.append(f"Tỷ lệ tiết kiệm đạt {ty_le_tiet_kiem:.1f}% tổng thu nhập (rất tốt).")
        elif ty_le_tiet_kiem >= 0:
            nhan_xet.append(f"Tỷ lệ tiết kiệm đạt {ty_le_tiet_kiem:.1f}% tổng thu nhập (nên cố gắng đạt >= 20%).")
        else:
            nhan_xet.append("Chi tiêu đang lớn hơn tổng thu nhập trong tháng này.")

    return {
        "thang_nam": thang_nam,
        "so_giao_dich": so_giao_dich,
        "tong_thu": tong_thu,
        "thu_co_dinh": thu_co_dinh,
        "thu_khong_co_dinh": thu_khong_co_dinh,
        "tong_chi": tong_chi,
        "chenh_lech": chenh_lech,
        "phan_tram_ns": phan_tram_ns,
        "nhom_chi_nhieu_nhat": nhom_chi_nhieu_nhat,
        "chi_theo_nhom": chi_theo_nhom,
        "muc_do": muc_do,
        "nhan_xet": nhan_xet,
    }