

# =========================
# KHAI BÁO DỮ LIỆU     TV1
# =========================
class Phim:
    def __init__(self, ten_phim, dao_dien, nam_phat_hanh, the_loai):
        self.ten_phim = ten_phim
        self.dao_dien = dao_dien
        self.nam_phat_hanh = nam_phat_hanh
        self.the_loai = the_loai

    def hien_thi(self):
        print(f"Ten phim: {self.ten_phim} | Dao dien: {self.dao_dien} | Nam: {self.nam_phat_hanh} | The loai: {self.the_loai}")


danh_sach_phim = []
TEN_FILE = "phim_data.txt"

# =========================
# THÊM - HIỂN THỊ - XÓA     TV2
# =========================

def them_phim():
    print("\n===== THEM PHIM =====")
    ten = input("Nhap ten phim: ")
    dao_dien = input("Nhap dao dien: ")
    nam = int(input("Nhap nam phat hanh: "))
    the_loai = input("Nhap the loai: ")

    danh_sach_phim.append(Phim(ten, dao_dien, nam, the_loai))
    print(">> Them phim thanh cong!")


def hien_thi_danh_sach():
    print("\n===== DANH SACH PHIM =====")
    if not danh_sach_phim:
        print("Danh sach rong!")
        return
    for i, phim in enumerate(danh_sach_phim, start=1):
        print(f"{i}. ", end="")
        phim.hien_thi()

def xoa_phim():
    ten_xoa = input("\nNhap ten phim can xoa: ").lower()
    for phim in danh_sach_phim:
        if phim.ten_phim.lower() == ten_xoa:
            danh_sach_phim.remove(phim)
            print(">> Xoa phim thanh cong!")
            return
    print(">> Khong tim thay phim can xoa!")


# =========================
# TÌM KIẾM - SẮP XẾP     TV3
# =========================
def tim_kiem_phim():
    tu_khoa = input("\nNhap tu khoa can tim: ").lower()
    tim_thay = False
    for phim in danh_sach_phim:
        if tu_khoa in phim.ten_phim.lower() or tu_khoa in phim.dao_dien.lower():
            phim.hien_thi()
            tim_thay = True
    if not tim_thay:
        print("Khong tim thay phim nao!")

def sap_xep_phim():
    print("\n1. Theo ten | 2. Theo nam")
    lua_chon = input("Chon: ")
    if lua_chon == "1":
        danh_sach_phim.sort(key=lambda p: p.ten_phim.lower())
    elif lua_chon == "2":
        danh_sach_phim.sort(key=lambda p: p.nam_phat_hanh)
    print(">> Da sap xep!")

    for p in danh_sach_phim:
        print(p.ten_phim, "-", p.nam_phat_hanh)


# =========================
# ĐỌC GHI FILE           TV4
# =========================

def luu_du_lieu():
    with open(TEN_FILE, "w", encoding="utf-8") as f:
        for phim in danh_sach_phim:
            chuoi = f"{phim.ten_phim}|{phim.dao_dien}|{phim.nam_phat_hanh}|{phim.the_loai}\n"
            f.write(chuoi)
    print(">> Da luu du lieu!")


def tai_du_lieu():
    global danh_sach_phim	
    danh_sach_phim = []
    with open(TEN_FILE, "r", encoding="utf-8") as f:
        for line in f:
            parts = line.strip().split("|")
            if len(parts) == 4:
                danh_sach_phim.append(Phim(parts[0], parts[1], int(parts[2]), parts[3]))
    print(">> Tai du lieu thanh cong!")

# ============================================================
# CHƯƠNG TRÌNH CHÍNH        TV5
# ============================================================

def main():

    while True:
        print("\n=== MENU ===\n1. Them | 2. Hien thi | 3. Sap xep | 4. Tim | 5. Xoa | 6. Luu | 7. Tai File | 0. Thoat")
        lua_chon = input("Nhap lua chon: ")

        if lua_chon == "1": them_phim()
        elif lua_chon == "2": hien_thi_danh_sach()
        elif lua_chon == "3": sap_xep_phim()
        elif lua_chon == "4": tim_kiem_phim()
        elif lua_chon == "5": xoa_phim()
        elif lua_chon == "6": luu_du_lieu()
        elif lua_chon == "7": tai_du_lieu()
        elif lua_chon == "0":
            luu_du_lieu()
            break

if __name__ == "__main__":
    main()

