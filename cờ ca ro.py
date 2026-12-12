import tkinter as tk

# --- 1. BIẾN TRẠNG THÁI ---
luot_choi = "X"   # Mặc định X đi trước
ban_co = [""] * 9
cac_nut = []
ket_thuc = False
mau_hong_dam = "#C71585"  # Hồng đậm cho hàng/cột/chéo thắng
mau_hong_hoa = "#FF1493"  # Hồng cho trường hợp hòa

# --- 2. HÀM XỬ LÝ LOGIC ---
def kiem_tra_ket_qua():
    duong_thang = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),  # 3 hàng ngang
        (0, 3, 6), (1, 4, 7), (2, 5, 8),  # 3 cột dọc
        (0, 4, 8), (2, 4, 6)              # 2 đường chéo
    ]
    for a, b, c in duong_thang:
        if ban_co[a] == ban_co[b] == ban_co[c] != "":
            return ban_co[a], (a, b, c)  # Trả về người thắng và bộ 3 ô thắng

    if "" not in ban_co:
        return "Hoa", None

    return None, None

def hien_thi_hang_thang(bo_ba_thang):
    """Chỉ giữ lại 3 ô thắng với chữ hồng đậm, các ô khác xóa chữ"""
    for idx, nut in enumerate(cac_nut):
        if idx in bo_ba_thang:
            nut.config(fg=mau_hong_dam)
        else:
            nut.config(text="")

def in_hong_khi_hoa():
    """Khi hòa: in hồng tất cả chữ X, O trên bàn cờ"""
    for nut in cac_nut:
        if nut.cget("text") != "":
            nut.config(fg=mau_hong_hoa)

def bam_o(vi_tri):
    global luot_choi, ket_thuc

    # Bỏ qua nếu ván đã kết thúc hoặc ô đã có quân
    if ket_thuc or ban_co[vi_tri] != "":
        return

    # Ghi quân cờ lên dữ liệu và nút bấm
    ban_co[vi_tri] = luot_choi
    mau_ban_dau = "red" if luot_choi == "X" else "blue"
    cac_nut[vi_tri].config(text=luot_choi, fg=mau_ban_dau)

    # Kiểm tra thắng / hòa
    kq, bo_ba_thang = kiem_tra_ket_qua()
    if kq in ("X", "O"):
        ket_thuc = True
        hien_thi_hang_thang(bo_ba_thang)
        lbl_ket_qua.config(text=f"chúc mừng {kq} đã chiến thắng", fg=mau_hong_dam)
    elif kq == "Hoa":
        ket_thuc = True
        in_hong_khi_hoa()
        lbl_ket_qua.config(text="chúc mừng X và O đã chiến thắng", fg=mau_hong_hoa)
    else:
        luot_choi = "O" if luot_choi == "X" else "X"
        lbl_luot.config(text=luot_choi, fg="red" if luot_choi == "X" else "blue")

def choi_lai():
    global luot_choi, ban_co, ket_thuc
    luot_choi = "X"
    ban_co = [""] * 9
    ket_thuc = False

    lbl_luot.config(text="X", fg="red")
    lbl_ket_qua.config(text="")

    for nut in cac_nut:
        nut.config(text="")

# --- 3. GIAO DIỆN TKINTER ---
root = tk.Tk()
root.title("Cờ ca rô 3x3")
root.resizable(False, False)

# Thanh trên cùng: bên trái "đến lượt của", bên phải "X"
khung_tren = tk.Frame(root, bd=1, relief="solid")
khung_tren.pack(fill="x", padx=10, pady=(10, 0))

tk.Label(khung_tren, text="đến lượt của", font=("Arial", 13, "bold"), anchor="w", padx=10, pady=8).pack(side="left")
lbl_luot = tk.Label(khung_tren, text="X", font=("Arial", 13, "bold"), fg="red", width=4, padx=8, pady=8)
lbl_luot.pack(side="right")

# Bàn cờ 3x3 ở giữa
khung_ban_co = tk.Frame(root)
khung_ban_co.pack(padx=10, pady=8)

for i in range(9):
    nut = tk.Button(
        khung_ban_co,
        text="",
        font=("Arial", 22, "bold"),
        width=5,
        height=2,
        command=lambda idx=i: bam_o(idx)
    )
    nut.grid(row=i // 3, column=i % 3, padx=2, pady=2)
    cac_nut.append(nut)

# Dòng thông báo kết quả (chỉ hiện khi thắng hoặc hòa)
lbl_ket_qua = tk.Label(root, text="", font=("Arial", 12, "bold"), pady=4)
lbl_ket_qua.pack()

# Nút chơi lại luôn hiển thị ở dưới cùng
btn_choi_lai = tk.Button(root, text="chơi lại", font=("Arial", 12, "bold"), pady=6, command=choi_lai)
btn_choi_lai.pack(fill="x", padx=10, pady=(2, 10))

root.mainloop()