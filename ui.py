import streamlit as st
import datetime
import altair as alt
import pandas as pd
import json
import os
from quan_ly_giao_dich import tao_ma_gd_moi
from thong_ke_va_quan_ly_ngan_sach import lay_danh_sach_thang_nam, tong_ket_va_danh_gia_thang
from tim_kiem_va_sap_xep import sap_xep_giao_dich

#CẤU HÌNH MÀU SẮC ĐỒNG BỘ CHO BẢNG & BIỂU ĐỒ
MAU_NHOM = {
    #Nhóm Chi
    "Ăn uống": "background-color: #FFE5D9; color: #9C3D10; font-weight: 600;",
    "Đi lại": "background-color: #DDF2FD; color: #0B5394; font-weight: 600;",
    "Mua sắm": "background-color: #FCE4EC; color: #AD1457; font-weight: 600;",
    "Giải trí": "background-color: #EDE7F6; color: #512DA8; font-weight: 600;",
    "Học tập": "background-color: #FFF8E1; color: #9A6700; font-weight: 600;",
    "Khác": "background-color: #ECEFF1; color: #37474F; font-weight: 600;",
    # Nhóm Thu nhập
    "Thu nhập cố định": "background-color: #D4EDDA; color: #155724; font-weight: 600;",
    "Thu nhập không cố định": "background-color: #D1ECF1; color: #0C5460; font-weight: 600;",
}

MAU_BIEU_DO = {
    "Ăn uống": "#F4845F",
    "Đi lại": "#4EA8DE",
    "Mua sắm": "#F06292",
    "Giải trí": "#9575CD",
    "Học tập": "#FFB74D",
    "Khác": "#90A4AE",
    "Thu nhập cố định": "#4CAF50",
    "Thu nhập không cố định": "#26A69A",
}

NHOM_CHI_HOP_LE = ["Ăn uống", "Đi lại", "Mua sắm", "Giải trí", "Học tập", "Khác"]
NHOM_THU_HOP_LE = ["Thu nhập cố định", "Thu nhập không cố định"]


def to_mau_dong_theo_nhom(row, ten_cot_nhom):
    nhom = row[ten_cot_nhom]
    style = MAU_NHOM.get(nhom, "background-color: #ECEFF1; color: #37474F; font-weight: 600;")
    return [style] * len(row)


#CẤU HÌNH TRANG
st.set_page_config(page_title="Quản Lý Thu Chi Cá Nhân", layout="wide")

st.markdown(
    """
    <style>
    [data-testid="stAppViewContainer"] {
        background-color: var(--background-color);
        color: var(--text-color);
    }

    [data-testid="stHeader"] {
        background-color: var(--background-color);
    }

    .main .block-container {
        max-width: 1440px;
        padding-top: 2rem;
        padding-bottom: 3rem;
    }

    [data-testid="stSidebar"] {
        background-color: var(--secondary-background-color);
        border-right: 1px solid rgba(128, 128, 128, 0.25);
    }

    h1, h2, h3 {
        color: var(--text-color);
        letter-spacing: -0.02em;
    }

    [data-testid="stMetric"] {
        padding: 1rem 1.1rem;
        border: 1px solid rgba(128, 128, 128, 0.25);
        border-radius: 16px;
        background-color: var(--secondary-background-color);
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.06);
        transition: transform 160ms ease, box-shadow 160ms ease;
    }

    [data-testid="stMetric"]:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 20px rgba(0, 0, 0, 0.12);
    }

    .stButton > button,
    [data-testid="stFormSubmitButton"] button {
        min-height: 2.7rem;
        border-radius: 11px;
        font-weight: 600;
        transition: transform 150ms ease, box-shadow 150ms ease, border-color 150ms ease;
    }

    .stButton > button:hover,
    [data-testid="stFormSubmitButton"] button:hover {
        transform: translateY(-2px);
        border-color: #14b8a6;
        box-shadow: 0 6px 16px rgba(15, 118, 110, 0.2);
    }

    .stButton > button:active,
    [data-testid="stFormSubmitButton"] button:active {
        transform: translateY(0) scale(0.98);
    }

    .stButton > button[kind="primary"],
    [data-testid="stFormSubmitButton"] button[kind="primary"] {
        border-color: transparent;
        background: linear-gradient(110deg, #0f766e, #14968b);
        color: #ffffff;
    }

    [data-testid="stTabs"] button {
        border-radius: 10px 10px 0 0;
        font-weight: 600;
        transition: color 150ms ease, background-color 150ms ease;
    }

    [data-testid="stTextInput"] input,
    [data-testid="stTextArea"] textarea,
    [data-testid="stDateInput"] input {
        border-radius: 10px;
    }

    [data-testid="stDataFrame"] {
        overflow: hidden;
        border: 1px solid rgba(128, 128, 128, 0.25);
        border-radius: 13px;
    }

    [data-testid="stAlert"] {
        border-radius: 12px;
    }

    @media (prefers-reduced-motion: reduce) {
        *, *::before, *::after {
            animation-duration: 0.01ms !important;
            transition-duration: 0.01ms !important;
        }
    }
    </style>
    """,
    unsafe_allow_html=True,
)

#KHỞI TẠO SESSION STATE
# --- KHỞI TẠO SESSION STATE ---
if "da_nhap_thong_tin" not in st.session_state:
    duong_dan_config = os.path.join(os.path.dirname(os.path.abspath(__file__)), "user_config.json")
    if os.environ.get("FROM_MAIN") == "1" and os.path.exists(duong_dan_config):
        try:
            with open(duong_dan_config, "r", encoding="utf-8") as f:
                data = json.load(f)
            if data.get("ho_ten") and float(data.get("ngan_sach", 0)) > 0:
                st.session_state.thong_tin_user = {
                    "ho_ten": data["ho_ten"],
                    "ngan_sach": float(data["ngan_sach"]),
                }
                st.session_state.da_nhap_thong_tin = True
            else:
                st.session_state.da_nhap_thong_tin = False
                st.session_state.thong_tin_user = {"ho_ten": "", "ngan_sach": 0.0}
        except (OSError, ValueError, KeyError, json.JSONDecodeError):
            st.session_state.da_nhap_thong_tin = False
            st.session_state.thong_tin_user = {"ho_ten": "", "ngan_sach": 0.0}
    else:
        st.session_state.da_nhap_thong_tin = False
        st.session_state.thong_tin_user = {"ho_ten": "", "ngan_sach": 0.0}
    if "ds_giao_dich" not in st.session_state:
        st.session_state.ds_giao_dich = []

#TRANG 1: NHẬP THÔNG TIN NGƯỜI DÙNG & NGÂN SÁCH BAN ĐẦU
def trang_nhap_thong_tin(chinh_sua=False):
    if chinh_sua:
        st.title("👤 CẬP NHẬT HỒ SƠ CÁ NHÂN")
        st.info("Bạn đang chỉnh sửa thông tin hồ sơ hiện tại. Các giao dịch sẽ được giữ nguyên.")
    else:
        st.title("💼 HỆ THỐNG QUẢN LÝ THU - CHI CÁ NHÂN")
    st.markdown("---")

    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if chinh_sua:
            st.subheader("✏️ Thay đổi thông tin / ngân sách")
        else:
            st.subheader("👋 Chào mừng! Vui lòng thiết lập hồ sơ cá nhân")
        with st.form("form_thong_tin_user"):
            ho_ten = st.text_input(
                "Họ và tên của bạn:",
                value=st.session_state.thong_tin_user.get("ho_ten", "") if chinh_sua else "",
                placeholder="Ví dụ: Nguyễn Văn A",
            )
            ngan_sach_str = st.text_input(
                "Ngân sách tối đa (VND):" if chinh_sua else "Ngân sách tối đa ban đầu (VND):",
                value=(
                    f"{float(st.session_state.thong_tin_user.get('ngan_sach', 0)):.0f}"
                    if chinh_sua else ""
                ),
                placeholder="Ví dụ: 5.000.000 hoặc 5000000",
            )
            submit = st.form_submit_button(
                "💾 Lưu thay đổi" if chinh_sua else "🚀 Bắt đầu sử dụng",
                use_container_width=True,
            )

            if submit:
                ten_sach = (ho_ten or "").strip()
                ns_sach = (ngan_sach_str or "").replace(".", "").replace(",", "").strip()
                if not ten_sach:
                    st.error("Vui lòng nhập họ và tên của bạn.")
                elif not ns_sach.isdigit() or float(ns_sach) <= 0:
                    st.error("Ngân sách tối đa phải là số dương hợp lệ.")
                else:
                    st.session_state.thong_tin_user = {
                        "ho_ten": ten_sach,
                        "ngan_sach": float(ns_sach),
                    }
                    st.session_state.da_nhap_thong_tin = True
                    st.session_state.dang_chinh_sua = False
                    st.rerun()

        if chinh_sua and st.button("↩️ Hủy, quay lại", use_container_width=True):
            st.session_state.dang_chinh_sua = False
            st.rerun()


#TRANG 2: QUẢN LÝ CHÍNH
def trang_quan_ly_chinh():
    user = st.session_state.thong_tin_user
    ds_gd = st.session_state.ds_giao_dich

    # Tính tổng thu / tổng chi
    tong_thu = sum(float(gd.get("so_tien", 0.0)) for gd in ds_gd if gd.get("loai") == "Thu")
    tong_chi = sum(float(gd.get("so_tien", 0.0)) for gd in ds_gd if gd.get("loai") == "Chi")
    ngan_sach = float(user.get("ngan_sach", 0.0))

    #SIDEBAR
    with st.sidebar:
        st.subheader(f"👋 Xin chào, {user.get('ho_ten', '')}")
        if st.button("⚙️ Đổi thông tin / Ngân sách", use_container_width=True):
            st.session_state.dang_chinh_sua = True
            st.rerun()

        st.markdown("---")
        st.metric("💰 Ngân Sách Tối Đa", f"{ngan_sach:,.0f} VND")
        st.metric("📥 Tổng Thu", f"+{tong_thu:,.0f} VND")
        st.metric("📤 Tổng Chi", f"-{tong_chi:,.0f} VND")
        #CẢNH BÁO NGÂN SÁCH
        # --- CẢNH BÁO NGÂN SÁCH (100% PYTHON THUẦN) ---
        st.divider()
        tong_nguon_chi = ngan_sach + tong_thu
        if tong_nguon_chi > 0:
            ty_le_chi = tong_chi / tong_nguon_chi
            con_lai = tong_nguon_chi - tong_chi

            if tong_chi > tong_nguon_chi:
                st.caption(f"Tiến độ chi tiêu: **{ty_le_chi * 100:.1f}%** hạn mức")
                st.progress(1.0)
                vuot = tong_chi - tong_nguon_chi
                st.error(f"Cảnh báo: Bạn đã chi vượt hạn mức **{vuot:,.0f} VND**!")
            elif ty_le_chi >= 0.8:
                st.caption(f"Tiến độ chi tiêu: **{ty_le_chi * 100:.1f}%** hạn mức")
                st.progress(min(ty_le_chi, 1.0))
                st.warning(f"Lưu ý: Bạn đã dùng **{ty_le_chi * 100:.1f}%** ngân sách (còn lại **{con_lai:,.0f} VND**).")
            else:
                st.caption(f"Tiến độ chi tiêu: **{ty_le_chi * 100:.1f}%** hạn mức")
                st.progress(min(ty_le_chi, 1.0))
                st.success(f"An toàn: Còn lại **{con_lai:,.0f} VND** để chi tiêu.")

    st.markdown(
        '<div style="color:#0f766e;font-size:0.78rem;font-weight:700;'
        'letter-spacing:0.12em;margin-bottom:0.25rem;">PERSONAL FINANCE</div>',
        unsafe_allow_html=True,
    )
    st.title("💸 QUẢN LÝ THU - CHI CÁ NHÂN")

    tab1, tab2 = st.tabs(["➕ Thêm giao dịch", "📊 Danh sách & Thống kê"])

    # TAB 1: THÊM GIAO DỊCH
    with tab1:
        st.subheader("🧾 Nhập giao dịch mới")
        thong_bao = st.session_state.pop("thong_bao_giao_dich", None)
        if thong_bao:
            st.success(thong_bao)

        phien_ban_form = st.session_state.get("phien_ban_form_giao_dich", 0)
        col_a, col_b = st.columns(2)

        with col_a:
            loai = st.selectbox(
                "Loại giao dịch:",
                ["Chi", "Thu"],
                key=f"loai_giao_dich_{phien_ban_form}",
            )
            ngay = st.date_input(
                "Ngày giao dịch:",
                value=datetime.date.today(),
                max_value=datetime.date.today(),
                key=f"ngay_giao_dich_{phien_ban_form}",
            )
            so_tien_str = st.text_input(
                "Số tiền (VND):",
                placeholder="Ví dụ: 150000",
                key=f"so_tien_giao_dich_{phien_ban_form}",
            )

        with col_b:
            if loai == "Chi":
                nhom_chon = st.selectbox(
                    "Nhóm chi tiêu:",
                    NHOM_CHI_HOP_LE,
                    key=f"nhom_chi_giao_dich_{phien_ban_form}",
                )
                if nhom_chon == "Khác":
                    ten_nhom_moi = st.text_input(
                        "Tên nhóm mới (Tùy chọn nếu chọn 'Khác'):",
                        placeholder="Ví dụ: Quà tặng, Từ thiện...",
                        key=f"nhom_moi_giao_dich_{phien_ban_form}",
                    )
                    nhom_luu = (ten_nhom_moi or "").strip() or "Khác"
                else:
                    nhom_luu = nhom_chon
            else:
                nhom_luu = st.selectbox(
                    "Nhóm thu nhập:",
                    NHOM_THU_HOP_LE,
                    key=f"nhom_thu_giao_dich_{phien_ban_form}",
                )

            ghi_chu = st.text_area(
                "Ghi chú:",
                placeholder="Ví dụ: Ăn trưa, lương partime...",
                key=f"ghi_chu_giao_dich_{phien_ban_form}",
            )

        if st.button("💾 Lưu giao dịch", type="primary", use_container_width=True):
            tien_sach = (so_tien_str or "").replace(".", "").replace(",", "").strip()
            if ngay > datetime.date.today():
                st.error("Ngày giao dịch không được lớn hơn hôm nay.")
            elif not tien_sach.isdigit() or float(tien_sach) <= 0:
                st.error("Số tiền phải là số dương hợp lệ.")
            else:
                ngay_str = ngay.strftime("%d/%m/%Y") if isinstance(ngay, datetime.date) else str(ngay)
                st.session_state.ds_giao_dich.append({
                    "ma_gd": tao_ma_gd_moi(st.session_state.ds_giao_dich, loai, ngay_str),
                    "ngay": ngay_str,
                    "loai": loai,
                    "nhom": nhom_luu,
                    "so_tien": float(tien_sach),
                    "ghi_chu": (ghi_chu or "").strip(),
                })
                st.session_state.thong_bao_giao_dich = "Đã lưu giao dịch thành công!"
                st.session_state.phien_ban_form_giao_dich = phien_ban_form + 1
                st.rerun()

    #TAB 2: DANH SÁCH & THỐNG KÊ
    with tab2:
        st.subheader("📋 Danh sách giao dịch")
        thong_bao_sua = st.session_state.pop("thong_bao_sua_giao_dich", None)
        if thong_bao_sua:
            st.success(thong_bao_sua)

        if ds_gd:
            # Tìm kiếm & Sắp xếp
            col_tk, col_sx = st.columns([2, 1])
            with col_tk:
                tu_khoa = (st.text_input("Tìm kiếm theo mã giao dịch, nhóm hoặc ghi chú:", "") or "").strip().lower()
            with col_sx:
                sap_xep = st.selectbox(
                    "Sắp xếp theo:",
                    [
                        "Mặc định",
                        "Ngày cũ đến mới",
                        "Ngày mới đến cũ",
                        "Số tiền thấp đến cao",
                        "Số tiền cao đến thấp",
                    ],
                )
            tu_khoa_lower = tu_khoa.strip().lower()
            ds_hien_thi = [
                gd for gd in st.session_state.ds_giao_dich
                if tu_khoa_lower in str(gd.get("ma_gd", "")).lower()
                   or tu_khoa_lower in str(gd.get("nhom", "")).lower()
                   or tu_khoa_lower in str(gd.get("ghi_chu", gd.get("noi_dung", ""))).lower()
            ]

            cach_sap_xep = {
                "Ngày cũ đến mới": ("ngay", False),
                "Ngày mới đến cũ": ("ngay", True),
                "Số tiền thấp đến cao": ("so_tien", False),
                "Số tiền cao đến thấp": ("so_tien", True),
            }
            if sap_xep in cach_sap_xep:
                tieu_chi, giam_dan = cach_sap_xep[sap_xep]
                ds_hien_thi = sap_xep_giao_dich(ds_hien_thi, tieu_chi, giam_dan)

            if not ds_hien_thi:
                st.info(f"Không tìm thấy giao dịch phù hợp với từ khóa: {tu_khoa}")
            else:
                df_gd = pd.DataFrame(ds_hien_thi)
                if "ma_gd" not in df_gd.columns:
                    df_gd["ma_gd"] = "—"
                if "ghi_chu" not in df_gd.columns:
                    df_gd["ghi_chu"] = df_gd.get("noi_dung", "")
                df_gd = df_gd.reindex(
                    columns=["ma_gd", "ngay", "loai", "nhom", "so_tien", "ghi_chu"]
                )
                df_gd_show = df_gd.copy()
                df_gd_show.columns = ["Mã GD", "Ngày", "Loại", "Nhóm", "Số tiền", "Ghi chú"]
                df_gd_show["Số tiền"] = df_gd_show["Số tiền"].apply(lambda x: f"{float(x):,.0f} VND")
                df_gd_show.index = df_gd_show.index + 1
                df_gd_show.index.name = "STT"
                st.dataframe(df_gd_show, use_container_width=True)
                #chuyển bảng dữ liệu thành csv có hỗ trợ Tiếng Việt
                csv_data = df_gd_show.to_csv(index=False).encode("utf-8-sig")

                st.download_button(
                    label="⬇️ Tải bảng thống kê",
                    data=csv_data,
                    file_name="thong_ke_giao_dich.csv",
                    mime="text/csv",
                )

            st.markdown("### Xem chi tiết / Chỉnh sửa giao dịch")
            lua_chon_giao_dich = st.selectbox(
                "Chọn giao dịch:",
                options=range(len(ds_gd)),
                format_func=lambda idx: (
                    f"{ds_gd[idx].get('ma_gd', 'Không có mã')} | "
                    f"{ds_gd[idx].get('ngay', '')} | "
                    f"{ds_gd[idx].get('loai', '')} | "
                    f"{float(ds_gd[idx].get('so_tien', 0)):,.0f} VND"
                ),
                key="giao_dich_chon_chi_tiet",
            )
            col_xem, col_sua = st.columns(2)
            with col_xem:
                if st.button("👁️ Xem chi tiết", use_container_width=True):
                    st.session_state.chi_tiet_giao_dich = lua_chon_giao_dich
                    st.session_state.giao_dich_dang_sua = None
                    st.rerun()
            with col_sua:
                if st.button("✏️ Chỉnh sửa giao dịch", use_container_width=True):
                    st.session_state.giao_dich_dang_sua = lua_chon_giao_dich
                    st.session_state.chi_tiet_giao_dich = None
                    st.session_state.phien_ban_sua_giao_dich = (
                        st.session_state.get("phien_ban_sua_giao_dich", 0) + 1
                    )
                    st.rerun()

            vi_tri_chi_tiet = st.session_state.get("chi_tiet_giao_dich")
            if vi_tri_chi_tiet is not None and 0 <= vi_tri_chi_tiet < len(ds_gd):
                gd_chi_tiet = ds_gd[vi_tri_chi_tiet]
                st.markdown("#### Chi tiết giao dịch")
                col_ct1, col_ct2, col_ct3 = st.columns(3)
                col_ct1.write(f"**Mã giao dịch:** {gd_chi_tiet.get('ma_gd', 'N/A')}")
                col_ct2.write(f"**Ngày:** {gd_chi_tiet.get('ngay', '')}")
                col_ct3.write(f"**Loại:** {gd_chi_tiet.get('loai', '')}")
                col_ct1.write(f"**Nhóm:** {gd_chi_tiet.get('nhom', '')}")
                col_ct2.write(f"**Số tiền:** {float(gd_chi_tiet.get('so_tien', 0)):,.0f} VND")
                col_ct3.write(
                    f"**Ghi chú:** {gd_chi_tiet.get('ghi_chu', gd_chi_tiet.get('noi_dung', ''))}"
                )

            vi_tri_dang_sua = st.session_state.get("giao_dich_dang_sua")
            if vi_tri_dang_sua is not None and 0 <= vi_tri_dang_sua < len(ds_gd):
                gd_dang_sua = ds_gd[vi_tri_dang_sua]
                ngay_mac_dinh = None
                for dinh_dang_ngay in ("%d/%m/%Y", "%Y-%m-%d"):
                    try:
                        ngay_mac_dinh = datetime.datetime.strptime(
                            str(gd_dang_sua.get("ngay", "")), dinh_dang_ngay
                        ).date()
                        break
                    except ValueError:
                        continue

                if ngay_mac_dinh is None:
                    st.error("Không thể chỉnh sửa: ngày giao dịch đang không đúng định dạng.")
                elif ngay_mac_dinh > datetime.date.today():
                    st.warning(
                        "Ngày giao dịch hiện tại đang ở tương lai; hãy chọn ngày hiện tại "
                        "hoặc quá khứ để lưu thay đổi."
                    )
                    ngay_mac_dinh = datetime.date.today()

                if ngay_mac_dinh is not None:
                    st.markdown("#### Chỉnh sửa giao dịch")
                    phien_ban_sua = st.session_state.get("phien_ban_sua_giao_dich", 0)
                    loai_cu = gd_dang_sua.get("loai", "Chi")
                    col_sua1, col_sua2 = st.columns(2)
                    with col_sua1:
                        loai_moi = st.selectbox(
                            "Loại giao dịch:",
                            ["Chi", "Thu"],
                            index=0 if loai_cu == "Chi" else 1,
                            key=f"loai_sua_giao_dich_{phien_ban_sua}",
                        )
                        ngay_moi = st.date_input(
                            "Ngày giao dịch:",
                            value=ngay_mac_dinh,
                            max_value=datetime.date.today(),
                            key=f"ngay_sua_giao_dich_{phien_ban_sua}",
                        )
                        so_tien_moi = st.text_input(
                            "Số tiền (VND):",
                            value=f"{float(gd_dang_sua.get('so_tien', 0)):,.0f}",
                            key=f"so_tien_sua_giao_dich_{phien_ban_sua}",
                        )

                    with col_sua2:
                        nhom_cu = str(gd_dang_sua.get("nhom", ""))
                        if loai_moi == "Chi":
                            nhom_options = list(NHOM_CHI_HOP_LE)
                            if nhom_cu and nhom_cu not in nhom_options:
                                nhom_options.insert(0, nhom_cu)
                            nhom_moi = st.selectbox(
                                "Nhóm chi tiêu:",
                                nhom_options,
                                index=nhom_options.index(nhom_cu)
                                if nhom_cu in nhom_options else 0,
                                key=f"nhom_sua_chi_{phien_ban_sua}",
                            )
                            if nhom_moi == "Khác":
                                ten_nhom_moi = st.text_input(
                                    "Tên nhóm mới:",
                                    key=f"ten_nhom_sua_{phien_ban_sua}",
                                )
                                nhom_moi = (ten_nhom_moi or "").strip() or "Khác"
                        else:
                            nhom_options = list(NHOM_THU_HOP_LE)
                            nhom_moi = st.selectbox(
                                "Nhóm thu nhập:",
                                nhom_options,
                                index=nhom_options.index(nhom_cu)
                                if nhom_cu in nhom_options else 0,
                                key=f"nhom_sua_thu_{phien_ban_sua}",
                            )

                        noi_dung_moi = st.text_area(
                            "Ghi chú:",
                            value=str(
                                gd_dang_sua.get(
                                    "ghi_chu",
                                    gd_dang_sua.get("noi_dung", ""),
                                )
                            ),
                            key=f"ghi_chu_sua_giao_dich_{phien_ban_sua}",
                        )

                    col_luu_sua, col_huy_sua = st.columns(2)
                    with col_luu_sua:
                        luu_thay_doi = st.button(
                            "💾 Lưu thay đổi",
                            type="primary",
                            use_container_width=True,
                        )
                    with col_huy_sua:
                        huy_thay_doi = st.button(
                            "↩️ Hủy chỉnh sửa",
                            use_container_width=True,
                        )

                    if huy_thay_doi:
                        st.session_state.giao_dich_dang_sua = None
                        st.rerun()

                    if luu_thay_doi:
                        tien_sach_moi = (so_tien_moi or "").replace(".", "").replace(",", "").strip()
                        if ngay_moi > datetime.date.today():
                            st.error("Ngày giao dịch không được lớn hơn hôm nay.")
                        elif not tien_sach_moi.isdigit() or float(tien_sach_moi) <= 0:
                            st.error("Số tiền phải là số dương hợp lệ.")
                        else:
                            giao_dich_cap_nhat = st.session_state.ds_giao_dich[vi_tri_dang_sua]
                            if isinstance(ngay_moi, tuple):
                                ngay_moi = ngay_moi[0] if ngay_moi else None
                            giao_dich_cap_nhat.update({
                                "ngay": ngay_moi.strftime("%d/%m/%Y") if ngay_moi else "",
                                "loai": loai_moi,
                                "nhom": nhom_moi,
                                "so_tien": float(tien_sach_moi),
                            })
                            truong_noi_dung = (
                                "ghi_chu" if "ghi_chu" in giao_dich_cap_nhat else "noi_dung"
                            )
                            giao_dich_cap_nhat.update({truong_noi_dung: (noi_dung_moi or "").strip()})

                            ma_cu = str(giao_dich_cap_nhat.get("ma_gd", ""))
                            if ma_cu.startswith(("THU", "CHI")):
                                tien_to_moi = "THU" if loai_moi == "Thu" else "CHI"
                                giao_dich_cap_nhat.update({"ma_gd": tien_to_moi + ma_cu[3:]})

                            st.session_state.giao_dich_dang_sua = None
                            st.session_state.chi_tiet_giao_dich = vi_tri_dang_sua
                            st.session_state.thong_bao_sua_giao_dich = (
                                "Cập nhật giao dịch thành công."
                            )
                            st.rerun()

            #XÓA GIAO DỊCH
            st.markdown("Xóa giao dịch")
            col_chon_xoa, col_nut_xoa = st.columns([3, 1])

            with col_chon_xoa:
                lua_chon_xoa = [
                    f"STT {i + 1} | {gd.get('loai', '')} - {gd.get('nhom', '')} ({float(gd.get('so_tien', 0)):,.0f} VND)"
                    for i, gd in enumerate(ds_gd)
                ]
                vi_tri_xoa = st.selectbox(
                    "Chọn giao dịch cần xóa:",
                    options=range(len(ds_gd)),
                    format_func=lambda idx: lua_chon_xoa[idx],
                    label_visibility="collapsed",
                )

            with col_nut_xoa:
                if st.button("🗑️ Xóa giao dịch", use_container_width=True):
                    st.session_state.ds_giao_dich.pop(vi_tri_xoa)
                    st.session_state.giao_dich_dang_sua = None
                    st.session_state.chi_tiet_giao_dich = None
                    st.rerun()
        else:
            st.info("Chưa có giao dịch nào. Hãy thêm giao dịch ở Tab 1.")

        st.markdown("---")

        #1.THỐNG KÊ CHI TIÊU THEO NHÓM (6 NHÓM GỒM CẢ KHÁC)
        st.subheader("🛍️ Thống kê chi tiêu theo nhóm")

        thong_ke_chi = {}
        for gd in ds_gd:
            if gd.get("loai") == "Chi":
                nhom = str(gd.get("nhom", "")).strip()
                if nhom not in NHOM_CHI_HOP_LE:
                    nhom = "Khác"
                thong_ke_chi[nhom] = thong_ke_chi.get(nhom, 0.0) + float(gd.get("so_tien", 0.0))

        if thong_ke_chi:
            col_bang_chi, col_bieu_do_chi = st.columns([1.2, 2])
            df_chi = pd.DataFrame(
                list(thong_ke_chi.items()),
                columns=["Nhóm chi tiêu", "Tổng tiền"],
            ).sort_values(by="Tổng tiền", ascending=False).reset_index(drop=True)

            with col_bang_chi:
                df_chi_display = df_chi.copy()
                df_chi_display["Tổng tiền"] = df_chi_display["Tổng tiền"].apply(lambda x: f"{x:,.0f} VND")
                df_chi_display.index = df_chi_display.index + 1
                df_chi_display.index.name = "STT"

                df_chi_mau = df_chi_display.style.apply(
                    lambda row: to_mau_dong_theo_nhom(row, "Nhóm chi tiêu"),
                    axis=1,
                )
                st.dataframe(df_chi_mau, use_container_width=True)

            with col_bieu_do_chi:
                bieu_do_chi = (
                    alt.Chart(df_chi)
                    .mark_bar(cornerRadiusTopLeft=6, cornerRadiusTopRight=6)
                    .encode(
                        x=alt.X("Nhóm chi tiêu:N", title="Nhóm", sort="-y"),
                        y=alt.Y("Tổng tiền:Q", title="Số tiền (VND)"),
                        color=alt.Color(
                            "Nhóm chi tiêu:N",
                            scale=alt.Scale(
                                domain=list(MAU_BIEU_DO.keys()),
                                range=list(MAU_BIEU_DO.values()),
                            ),
                            legend=None,
                        ),
                        tooltip=[
                            alt.Tooltip("Nhóm chi tiêu:N", title="Nhóm"),
                            alt.Tooltip("Tổng tiền:Q", title="Tổng tiền", format=",.0f"),
                        ],
                    )
                    .properties(height=300)
                )
                st.altair_chart(bieu_do_chi, use_container_width=True)
        else:
            st.info("Chưa có khoản chi tiêu nào để thống kê theo nhóm.")

        st.markdown("---")

        #2. THỐNG KÊ THU NHẬP THEO NHÓM (CHỈ 2 NHÓM: CỐ ĐỊNH / KHÔNG CỐ ĐỊNH)
        st.subheader("💵 Thống kê thu nhập theo nhóm")

        thong_ke_thu = {
            "Thu nhập cố định": 0.0,
            "Thu nhập không cố định": 0.0,
        }
        for gd in ds_gd:
            if gd.get("loai") == "Thu":
                nhom = str(gd.get("nhom", "")).strip()
                if nhom not in thong_ke_thu:
                    nhom = "Thu nhập không cố định"
                thong_ke_thu[nhom] += float(gd.get("so_tien", 0.0))

        if sum(thong_ke_thu.values()) > 0:
            col_bang_thu, col_bieu_do_thu = st.columns([1.2, 2])
            df_thu = pd.DataFrame(
                list(thong_ke_thu.items()),
                columns=["Nhóm thu nhập", "Tổng tiền"],
            )

            with col_bang_thu:
                df_thu_display = df_thu.copy()
                df_thu_display["Tổng tiền"] = df_thu_display["Tổng tiền"].apply(lambda x: f"{x:,.0f} VND")
                df_thu_display.index = df_thu_display.index + 1
                df_thu_display.index.name = "STT"

                df_thu_mau = df_thu_display.style.apply(
                    lambda row: to_mau_dong_theo_nhom(row, "Nhóm thu nhập"),
                    axis=1,
                )
                st.dataframe(df_thu_mau, use_container_width=True)

            with col_bieu_do_thu:
                bieu_do_thu = (
                    alt.Chart(df_thu)
                    .mark_bar(cornerRadiusTopLeft=6, cornerRadiusTopRight=6)
                    .encode(
                        x=alt.X("Nhóm thu nhập:N", title="Nhóm", sort="-y"),
                        y=alt.Y("Tổng tiền:Q", title="Số tiền (VND)"),
                        color=alt.Color(
                            "Nhóm thu nhập:N",
                            scale=alt.Scale(
                                domain=["Thu nhập cố định", "Thu nhập không cố định"],
                                range=["#4CAF50", "#26A69A"],
                            ),
                            legend=None,
                        ),
                        tooltip=[
                            alt.Tooltip("Nhóm thu nhập:N", title="Nhóm"),
                            alt.Tooltip("Tổng tiền:Q", title="Tổng tiền", format=",.0f"),
                        ],
                    )
                    .properties(height=280)
                )
                st.altair_chart(bieu_do_thu, use_container_width=True)
        else:
                st.info("Chưa có khoản thu nhập nào để thống kê theo nhóm.")

        st.divider()
        st.subheader("📈 Tổng kết & Đánh giá theo tháng")
        ds_thang = lay_danh_sach_thang_nam(st.session_state.ds_giao_dich)
        if not ds_thang:
            st.info("Chưa có dữ liệu giao dịch để tổng kết theo tháng.")
        else:
            thang_chon = st.selectbox("Chọn tháng cần tổng kết (MM/YYYY):", ds_thang)
            ngan_sach = float(st.session_state.thong_tin_user.get("ngan_sach", 0.0))
            kq = tong_ket_va_danh_gia_thang(st.session_state.ds_giao_dich, thang_chon, ngan_sach)

            c1, c2 = st.columns(2)
            c1.metric("Tổng thu", f"{kq['tong_thu']:,.0f} VND")
            c2.metric("Tổng chi", f"{kq['tong_chi']:,.0f} VND")

            c3, c4 = st.columns(2)
            c3.metric("Chênh lệch (Thu - Chi)", f"{kq['chenh_lech']:,.0f} VND")
            c4.metric("% Ngân sách đã dùng", f"{kq['phan_tram_ns']:.1f}%")

            st.caption(
                f"Chi tiết thu nhập — Cố định: {kq['thu_co_dinh']:,.0f} VND | "
                f"Không cố định: {kq['thu_khong_co_dinh']:,.0f} VND | "
                f"Số giao dịch: {kq['so_giao_dich']}"
            )

            noi_dung_danh_gia = "\n".join(f"- {dong}" for dong in kq["nhan_xet"])
            if kq["muc_do"] == "error":
                st.error(noi_dung_danh_gia)
            elif kq["muc_do"] == "warning":
                st.warning(noi_dung_danh_gia)
            elif kq["muc_do"] == "success":
                st.success(noi_dung_danh_gia)
            else:
                st.info(noi_dung_danh_gia)

#ĐIỀU HƯỚNG TRANG
if "dang_chinh_sua" not in st.session_state:
    st.session_state.dang_chinh_sua = False

if not st.session_state.da_nhap_thong_tin:
    trang_nhap_thong_tin()
elif st.session_state.dang_chinh_sua:
    trang_nhap_thong_tin(chinh_sua=True)
else:
    trang_quan_ly_chinh()