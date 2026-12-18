import os
import sys
import subprocess
import json
from luu_tru_csv import (
    luu_danh_sach_csv,
    doc_danh_sach_csv
)
from quan_ly_giao_dich import (
    them_giao_dich,
    hien_thi_danh_sach,
    nhap_so_tien_hop_le,
)
from thong_ke_va_quan_ly_ngan_sach import(
    thong_ke_chi_tieu_theo_nhom,
    canh_bao_ngan_sach
)
from tinh_toan_tai_chinh import(
    tinh_tong_thu,
    tinh_tong_chi,
    tinh_so_du
)

from tim_kiem_va_sap_xep import (
    tim_kiem_giao_dich,
    sap_xep_giao_dich
)


def chay_giao_dien_web():
    """Khởi chạy giao diện Streamlit (ui.py)."""
    duong_dan_ui = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ui.py")
    subprocess.run([sys.executable, "-m", "streamlit", "run", duong_dan_ui])

def main():
    ho_ten = input("Nhập họ và tên của bạn: ").strip()
    while not ho_ten:
        ho_ten = input("Họ và tên không được để trống, vui lòng nhập lại: ").strip()
    ngan_sach_goc = nhap_so_tien_hop_le()
    # (Sau khi nhập và kiểm tra ngân_sach hợp lệ)
    with open("user_config.json", "w", encoding="utf-8") as f:
        json.dump({"ho_ten": ho_ten, "ngan_sach": ngan_sach_goc}, f, ensure_ascii=False, indent=2)
    danh_sach_giao_dich = []
    print("=== THIẾT LẬP NGÂN SÁCH BAN ĐẦU ===")

    def chay_giao_dien_web():
        """Khởi chạy giao diện Streamlit (ui.py)."""
        duong_dan_ui = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ui.py")
        env = os.environ.copy()
        env["FROM_MAIN"] = "1"
        subprocess.run([sys.executable, "-m", "streamlit", "run", duong_dan_ui], env=env)

    while True:
        print("\n" + "=" * 40)
        print("CHƯƠNG TRÌNH QUẢN LÝ THU - CHI CÁ NHÂN")
        print("=" * 40)
        print("0. Thoát chương trình")
        print("1. Thêm giao dịch mới")
        print("2. Hiển thị danh sách giao dịch")
        print("3. Tìm kiếm giao dịch")
        print("4. Sắp xếp giao dịch")
        print("5. Thống kê & Ngân sách")
        print("6. Mở giao diện Web")
        print("-" * 40)

        lua_chon = input("Nhập lựa chọn của bạn (1-6, hoặc 0 để thoát): ").strip()

        if lua_chon == "1":
            them_giao_dich(danh_sach_giao_dich)

        elif lua_chon == "2":
            hien_thi_danh_sach(danh_sach_giao_dich)

        elif lua_chon=="3":
            if not danh_sach_giao_dich:
                print("Chưa có giao dịch để tìm kiếm")
            else:
                tu_khoa = input("Nhập từ khóa tìm kiếm (ngày, loại, nhóm hoặc nội dung): ").strip()
                ket_qua = tim_kiem_giao_dich(danh_sach_giao_dich, tu_khoa)
                if not ket_qua:
                    print(f"Không tìm thấy giao dịch nào khớp với '{tu_khoa}'.")
                else:
                    print(f"\n--- KẾT QUẢ TÌM KIẾM ({len(ket_qua)} giao dịch) ---")
                    hien_thi_danh_sach(ket_qua)
        elif lua_chon == "4":
            if not danh_sach_giao_dich:
                print("Chưa có giao dịch nào để sắp xếp.")
            else:
                print("\n--- SẮP XẾP GIAO DỊCH ---")
                print("1. Theo ngày (Cũ nhất -> Mới nhất)")
                print("2. Theo ngày (Mới nhất -> Cũ nhất)")
                print("3. Theo số tiền (Thấp -> Cao)")
                print("4. Theo số tiền (Cao -> Thấp)")
                chon_sx = input("Chọn cách sắp xếp (1-4): ").strip()

                if chon_sx == "1":
                    ds_sx = sap_xep_giao_dich(danh_sach_giao_dich, tieu_chi="ngay", giam_dan=False)
                elif chon_sx == "2":
                    ds_sx = sap_xep_giao_dich(danh_sach_giao_dich, tieu_chi="ngay", giam_dan=True)
                elif chon_sx == "3":
                    ds_sx = sap_xep_giao_dich(danh_sach_giao_dich, tieu_chi="so_tien", giam_dan=False)
                elif chon_sx == "4":
                    ds_sx = sap_xep_giao_dich(danh_sach_giao_dich, tieu_chi="so_tien", giam_dan=True)
                else:
                    print("Lựa chọn không hợp lệ!")
                    ds_sx = None

                if ds_sx is not None:
                    print("\n--- DANH SÁCH SAU KHI SẮP XẾP ---")
                    hien_thi_danh_sach(ds_sx)

        elif lua_chon == "5":
            tong_thu = tinh_tong_thu(danh_sach_giao_dich)
            tong_chi = tinh_tong_chi(danh_sach_giao_dich)
            so_du = ngan_sach_goc + tinh_so_du(danh_sach_giao_dich)

            print("\n--- TỔNG QUAN TÀI CHÍNH ---")
            print(f"Ngân sách ban đầu : {ngan_sach_goc:,.0f} VND")
            print(f"Tổng thu nhập thêm: {tong_thu:,.0f} VND")
            print(f"Tổng chi tiêu     : {tong_chi:,.0f} VND")
            print(f"Số dư hiện tại    : {so_du:,.0f} VND")

            thong_ke_chi_tieu_theo_nhom(danh_sach_giao_dich)
            canh_bao_ngan_sach(danh_sach_giao_dich, ngan_sach_goc + tong_thu)

        elif lua_chon == "6":
            print("Đang mở giao diện Web Streamlit...")
            chay_giao_dien_web()
            break

        elif lua_chon == "0":
            print("Đã thoát chương trình.")
            break

        else:
            print("Lựa chọn không hợp lệ! Vui lòng nhập số từ 0 đến 6.")


if __name__ == "__main__":
    main()