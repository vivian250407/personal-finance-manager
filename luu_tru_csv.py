import csv
import os
from datetime import datetime

FILE_PATH = "danh_sach_giao_dich.csv"
FIELD_NAMES = ["ma_gd", "ngay", "loai", "nhom", "so_tien", "noi_dung"]


def luu_danh_sach_csv(danh_sach, file_path=FILE_PATH):
    # Ghi danh sách giao dịch ra tệp CSV.
    try:
        with open(file_path, mode="w", newline="", encoding="utf-8-sig") as f:
            writer = csv.DictWriter(f, fieldnames=FIELD_NAMES)
            writer.writeheader()
            writer.writerows(danh_sach)
        print(f"Đã lưu thành công {len(danh_sach)} giao dịch vào tệp '{file_path}'.")
        return True
    except Exception as e:
        print(f"Lỗi khi ghi tệp CSV: {e}")
        return False


def doc_danh_sach_csv(file_path=FILE_PATH):
    # Đọc dữ liệu từ tệp CSV và chuyển đổi thành danh sách giao dịch
    danh_sach = []
    co_cap_nhat=False
    if not os.path.exists(file_path):
        print(f"Tệp '{file_path}' chưa tồn tại. Khởi tạo danh sách rỗng")
        return danh_sach
    try:
        with open(file_path, mode="r", encoding="utf-8-sig") as f:
            reader = csv.DictReader(f)
            for row in reader:
                ma_gd=row.get("ma_gd","").strip()
                if not ma_gd:
                    tien_to_loai="CHI" if row.get("loai","").strip()=="Chi" else "THU"
                    try:
                        ngay_obj=datetime.strptime(row.get("ngay","").strip(), "%d/%m/%Y")
                        chuoi_ngay=ngay_obj.strftime("%Y%m%d")
                    except ValueError:
                        chuoi_ngay="00000000"
                    tien_to=f"{tien_to_loai}{chuoi_ngay}"
                    stt_max=0
                    for gd in danh_sach:
                        ma_cu=str(gd.get("ma_gd","")).strip()
                        if ma_cu.startswith(tien_to):
                            phan_so=ma_cu[len(tien_to):]
                            if phan_so.isdigit():
                                stt_max=max(stt_max, int(phan_so))
                    ma_gd=f"{tien_to}{stt_max+1:03d}"
                    co_cap_nhat=True

                giao_dich = {
                    "ma_gd": ma_gd,
                    "ngay": row.get("ngay", "").strip(),
                    "loai": row.get("loai", "").strip(),
                    "nhom": row.get("nhom", "").strip(),
                    "so_tien": float(row.get("so_tien", 0.0)),
                    "noi_dung": row.get("noi_dung", "").strip(),
                }
                danh_sach.append(giao_dich)

        if co_cap_nhat:
            luu_danh_sach_csv(danh_sach, file_path)

        print(f"Nạp thành công {len(danh_sach)} giao dịch từ tệp '{file_path}'.")
    except Exception as e:
        print(f"Lỗi khi đọc tệp CSV: {e}")
    return danh_sach


if __name__ == "__main__":
    # Dữ liệu mẫu để chạy thử
    ds_mau = [
        {"ma_gd": "THU2026031501", "ngay": "15/03/2026", "loai": "Thu", "nhom": "Lương", "so_tien": 15000000, "noi_dung": "Lương tháng 3"},
        {"ma_gd": "CHI2026031602", "ngay": "16/03/2026", "loai": "Chi", "nhom": "Ăn uống", "so_tien": 50000, "noi_dung": "Ăn trưa"},
    ]

    # 1. Chạy thử hàm ghi file
    luu_danh_sach_csv(ds_mau)

    # 2. Chạy thử hàm đọc file
    du_lieu_doc = doc_danh_sach_csv()
    print(du_lieu_doc)