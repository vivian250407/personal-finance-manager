import csv
import os
import random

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
    if not os.path.exists(file_path):
        print(f"Tệp '{file_path}' chưa tồn tại. Khởi tạo danh sách rỗng")
        return danh_sach
    try:
        with open(file_path, mode="r", encoding="utf-8-sig") as f:
            reader = csv.DictReader(f)
            for row in reader:
                giao_dich = {
                    "ma_gd": row.get("ma_gd", "").strip(),
                    "ngay": row.get("ngay", "").strip(),
                    "loai": row.get("loai", "").strip(),
                    "nhom": row.get("nhom", "").strip(),
                    "so_tien": float(row.get("so_tien", 0.0)),
                    "noi_dung": row.get("noi_dung", "").strip(),
                }
                danh_sach.append(giao_dich)

        # Tự động tạo ma_gd 6 chữ số nếu dòng cũ bị thiếu, sau đó lưu lại vào file CSV
        co_cap_nhat = False
        cac_ma_da_co = {gd["ma_gd"] for gd in danh_sach if gd["ma_gd"]}
        for gd in danh_sach:
            if not gd["ma_gd"]:
                while True:
                    ma_moi = str(random.randint(100000, 999999))
                    if ma_moi not in cac_ma_da_co:
                        gd["ma_gd"] = ma_moi
                        cac_ma_da_co.add(ma_moi)
                        co_cap_nhat = True
                        break

        if co_cap_nhat:
            luu_danh_sach_csv(danh_sach, file_path)

        print(f"Nạp thành công {len(danh_sach)} giao dịch từ tệp '{file_path}'.")
    except Exception as e:
        print(f"Lỗi khi đọc tệp CSV: {e}")
    return danh_sach


if __name__ == "__main__":
    # Dữ liệu mẫu để chạy thử
    ds_mau = [
        {"ma_gd": "123421", "ngay": "15/03/2026", "loai": "Thu", "nhom": "Lương", "so_tien": 15000000, "noi_dung": "Lương tháng 3"},
        {"ma_gd": "789654", "ngay": "16/03/2026", "loai": "Chi", "nhom": "Ăn uống", "so_tien": 50000, "noi_dung": "Ăn trưa"},
    ]

    # 1. Chạy thử hàm ghi file
    luu_danh_sach_csv(ds_mau)

    # 2. Chạy thử hàm đọc file
    du_lieu_doc = doc_danh_sach_csv()
    print(du_lieu_doc)