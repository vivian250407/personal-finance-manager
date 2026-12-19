from datetime import datetime

def chuan_hoa_tu_khoa_ngay(tu_khoa):
    """Nếu từ khóa là ngày dạng d/m/yyyy (vd: 1/1/2026), chuẩn hóa thành dd/mm/yyyy (01/01/2026)."""
    try:
        ngay_obj = datetime.strptime(tu_khoa, "%d/%m/%Y")
        return ngay_obj.strftime("%d/%m/%Y")
    except ValueError:
        return tu_khoa


def tim_kiem_giao_dich(danh_sach, tu_khoa):
    """Tìm kiếm giao dịch theo ngày, loại, nhóm hoặc nội dung."""
    tu_khoa_chuan = str(tu_khoa or "").strip().lower()
    if not tu_khoa_chuan:
        return list(danh_sach)

    # Chuẩn hóa nếu người dùng nhập ngày thiếu số 0 (ví dụ: 1/1/2026 -> 01/01/2026)
    tu_khoa_ngay = chuan_hoa_tu_khoa_ngay(tu_khoa_chuan)

    ket_qua = []
    for gd in danh_sach:
        ma_gd=str(gd.get("ma_gd","")).lower()
        ngay = str(gd.get("ngay", "")).lower()
        loai = str(gd.get("loai", "")).lower()
        nhom = str(gd.get("nhom", "")).lower()
        noi_dung = str(gd.get("noi_dung", "")).lower()

        if (
            tu_khoa_chuan in ma_gd
            or tu_khoa_chuan in ngay
            or tu_khoa_ngay in ngay
            or tu_khoa_chuan in loai
            or tu_khoa_chuan in nhom
            or tu_khoa_chuan in noi_dung
        ):
            ket_qua.append(gd)

    return ket_qua


def sap_xep_giao_dich(danh_sach, tieu_chi, giam_dan=False):
    """Sắp xếp giao dịch theo 'ngay' hoặc 'so_tien'."""
    tieu_chi_chuan = str(tieu_chi or "").strip().lower()

    if tieu_chi_chuan == "ngay":
        def lay_ngay(gd):
            ngay_str = str(gd.get("ngay", "")).strip()
            for fmt in ("%d/%m/%Y", "%Y-%m-%d"):
                try:
                    return datetime.strptime(ngay_str, fmt)
                except ValueError:
                    continue
            return datetime.min

        return sorted(danh_sach, key=lay_ngay, reverse=giam_dan)

    elif tieu_chi_chuan == "so_tien":
        return sorted(
            danh_sach,
            key=lambda gd: float(gd.get("so_tien", 0)),
            reverse=giam_dan,
        )

    else:
        raise ValueError("Tiêu chí phải là 'ngay' hoặc 'so_tien'.")