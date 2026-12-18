
def tinh_tong_thu(danh_sach):
    tong_thu = 0.0
    for gd in danh_sach:
        if gd.get('loai') == 'Thu':
            tong_thu += gd.get('so_tien', 0.0)
    return tong_thu

def tinh_tong_chi(danh_sach):
    tong_chi = 0.0
    for gd in danh_sach:
        if gd.get('loai') == 'Chi':
            tong_chi += gd.get('so_tien', 0.0)
    return tong_chi

def tinh_so_du(danh_sach):
    return tinh_tong_thu(danh_sach) - tinh_tong_chi(danh_sach)