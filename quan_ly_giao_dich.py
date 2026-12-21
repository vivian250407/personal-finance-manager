from datetime import datetime, date

def tao_ma_gd_moi(danh_sach,loai,ngay_str):
    #xác định tiền tố Chi hoặc Thu
    tien_to_loai = "CHI" if str(loai).strip().lower() == "chi" else "THU"

    #đổi ngày dd/mm/yy =>yymmdd
    ngay_obj=datetime.strptime(ngay_str,"%d/%m/%Y")
    chuoi_ngay=ngay_obj.strftime("%Y%m%d")

    tien_to=f"{tien_to_loai}{chuoi_ngay}"

    #tìm số thứ tự lớn nhất có cùng tiền tố (cùng loại + cùng ngày)
    stt_max=0
    for gd in danh_sach:
        ma_cu=str(gd.get("ma_gd","")).strip()
        if ma_cu.startswith(tien_to):
            phan_so=ma_cu[len(tien_to):]
            if phan_so.isdigit():
                stt_max=max(stt_max,int(phan_so))
    return f"{tien_to}{stt_max+1:03d}"

def nhap_ngay_hop_le():
    ngay_toi_thieu = date(2020, 1, 1)
    while True:
        ngay = input("Nhập ngày (dd/mm/yyyy, vd: 1/2/2026): ").strip()
        try:
            ngay_hop_le = datetime.strptime(ngay, "%d/%m/%Y").date()
            hom_nay = date.today()

            if ngay_hop_le < ngay_toi_thieu:
                print("Năm nhập tối thiểu phải từ năm 2020 trở đi! Vui lòng nhập lại.")
                continue

            if ngay_hop_le > hom_nay:
                print(f"Ngày nhập không được lớn hơn hôm nay ({hom_nay.strftime('%d/%m/%Y')})! Vui lòng nhập lại.")
                continue

            return ngay_hop_le.strftime("%d/%m/%Y")

        except ValueError:
            print("Ngày không hợp lệ! Vui lòng nhập lại (ví dụ: 1/2/2026 hoặc 01/02/2026).")


def nhap_loai_giao_dich():
    while True:
        loai = input("Nhập loại (Thu / Chi): ").strip().capitalize()
        if loai in ["Thu", "Chi"]:
            return loai
        print("Loại không hợp lệ! Vui lòng chỉ nhập 'Thu' hoặc 'Chi'.")


def chon_nhom_chi_tieu():
    cac_nhom = ["Ăn uống", "Đi lại", "Mua sắm", "Giải trí", "Học tập", "Khác"]
    print("\nChọn nhóm chi tiêu:")
    for i, nhom in enumerate(cac_nhom, 1):
        print(f"{i}. {nhom}")
    while True:
        lua_chon = input(f"Chọn nhóm (1-{len(cac_nhom)}): ").strip()
        if lua_chon.isdigit():
            index = int(lua_chon) - 1
            if 0 <= index < len(cac_nhom):
                if cac_nhom[index] == "Khác":
                    nhom_khac = input("Nhập nhóm chi tiêu mới của bạn: ").strip()
                    return nhom_khac if nhom_khac else "Khác"
                return cac_nhom[index]
        print(f"Lựa chọn không hợp lệ! Vui lòng chọn số từ 1 đến {len(cac_nhom)}.")


def chon_nhom_thu_nhap():
    nhom_thu_nhap = ["Cố định", "Không cố định"]
    print("\nChọn nhóm thu nhập:")
    for i, nhom in enumerate(nhom_thu_nhap, 1):
        print(f"{i}.{nhom}")


def kiem_tra_tien_hop_le(chuoi_tien):
    if "." not in chuoi_tien and "," not in chuoi_tien:
        return chuoi_tien.isdigit() and not chuoi_tien.startswith("0")

    if "." in chuoi_tien and "," in chuoi_tien:
        return False

    dau = "." if "." in chuoi_tien else ","
    cac_nhom = chuoi_tien.split(dau)

    nhom_dau = cac_nhom[0]
    if not (nhom_dau.isdigit() and 1 <= len(nhom_dau) <= 3 and not nhom_dau.startswith("0")):
        return False

    for nhom in cac_nhom[1:]:
        if not (nhom.isdigit() and len(nhom) == 3):
            return False

    return True


def nhap_so_tien_hop_le():
    while True:
        chuoi_tien = input("Nhập số tiền (vd: 5000, 5.000 hoặc 5,000): ").strip()
        if kiem_tra_tien_hop_le(chuoi_tien):
            chuoi_sach = chuoi_tien.replace(".", "").replace(",", "")
            return float(chuoi_sach)
        print("Số tiền không hợp lệ! Phải lớn hơn 0 và đúng định dạng hàng nghìn.")


def them_giao_dich(danh_sach):
    print("\n--- NHẬP GIAO DỊCH MỚI ---")
    ngay = nhap_ngay_hop_le()
    loai = nhap_loai_giao_dich()
    ma_gd = tao_ma_gd_moi(danh_sach, loai, ngay)

    if loai == "Chi":
        nhom = chon_nhom_chi_tieu()
    else:
        print("Chọn nhóm thu nhập:")
        print("  1. Thu nhập cố định")
        print("  2. Thu nhập không cố định")
        chon_thu = input("Lựa chọn (1/2): ").strip()
        if chon_thu == "1":
            nhom = "Thu nhập cố định"
        else:
            nhom = "Thu nhập không cố định"
    so_tien = nhap_so_tien_hop_le()

    noi_dung = input("Nhập nội dung chi tiết: ").strip()
    while not noi_dung:
        print("Nội dung không được để trống!")
        noi_dung = input("Nhập lại nội dung: ").strip()

    giao_dich = {
        "ma_gd": ma_gd,
        "ngay": ngay,
        "loai": loai,
        "nhom": nhom,
        "so_tien": so_tien,
        "noi_dung": noi_dung,
    }
    danh_sach.append(giao_dich)
    print(f"Thêm giao dịch thành công! (Mã GD: {ma_gd} | Số tiền đã lưu: {so_tien:,.0f} VND)")


def hien_thi_danh_sach(danh_sach):
    print("\n--- DANH SÁCH GIAO DỊCH ---")
    if not danh_sach:
        print("Chưa có giao dịch nào được lưu.")
        return

    for i, gd in enumerate(danh_sach, 1):
        ma_gd = gd.get("ma_gd", "N/A")
        thong_tin_nhom = f" | Nhóm: {gd['nhom']}" if gd["loai"] == "Chi" else ""
        print(
            f"{i}. [Mã: {ma_gd}] [{gd['ngay']}] {gd['loai']}{thong_tin_nhom} | "
            f"Số tiền: {gd['so_tien']:,.0f} VND | Nội dung: {gd['noi_dung']}"
        )