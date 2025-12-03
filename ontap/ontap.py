import json
import os
import matplotlib.pyplot as plt

FILE = "data.json"     

# HÀM PHỤ

def xep_loai(diem_tb):
    if diem_tb >= 8:
        return "Giỏi"
    elif diem_tb >= 6.5:
        return "Khá"
    elif diem_tb >= 5:
        return "Trung Bình"
    else:
        return "Yếu"

# 1. LOAD DATA

def load_data():
    if not os.path.exists(FILE):
        return []

    with open(FILE, "r", encoding="utf-8") as f:
        ds = json.load(f)

    # Đảm bảo đúng kiểu dữ liệu
    for sv in ds:
        sv["diem_toan"] = float(sv["diem_toan"])
        sv["diem_ly"] = float(sv["diem_ly"])
        sv["diem_hoa"] = float(sv["diem_hoa"])
        sv["diem_tb"] = float(sv["diem_tb"])

    return ds
# 2. SAVE JSON
def save_data(ds):
    with open(FILE, "w", encoding="utf-8") as f:
        json.dump(ds, f, indent=4, ensure_ascii=False)
# 3. HIỂN THỊ

def hien_thi(ds):
    if not ds:
        print("Danh sách rỗng.")
        return

    print(f"{'ID':<10}{'Tên':<20}{'Toán':<6}{'Lý':<6}{'Hóa':<6}{'TB':<6}{'Loại':<10}")
    print("-"*70)

    for sv in ds:
        print(f"{sv['id']:<10}{sv['ten']:<20}{sv['diem_toan']:<6}{sv['diem_ly']:<6}{sv['diem_hoa']:<6}{sv['diem_tb']:<6}{sv['xep_loai']:<10}")

# 4. THÊM SV
def them_sv(ds):
    id_sv = input("Nhập mã SV: ")
    if any(sv["id"] == id_sv for sv in ds):
        print(" Mã SV đã tồn tại.")
        return

    ten = input("Nhập tên: ")

    try:
        toan = float(input("Điểm Toán: "))
        ly = float(input("Điểm Lý: "))
        hoa = float(input("Điểm Hóa: "))
    except:
        print(" Điểm phải là số.")
        return

    if not all(0 <= d <= 10 for d in [toan, ly, hoa]):
        print(" Điểm phải từ 0–10.")
        return

    tb = round((toan + ly + hoa) / 3, 2)
    loai = xep_loai(tb)

    ds.append({
        "id": id_sv,
        "ten": ten,
        "diem_toan": toan,
        "diem_ly": ly,
        "diem_hoa": hoa,
        "diem_tb": tb,
        "xep_loai": loai
    })

    print(" Thêm thành công!")

# 5. CẬP NHẬT

def cap_nhat(ds):
    ma = input("Nhập mã SV cần sửa: ")

    for sv in ds:
        if sv["id"] == ma:

            try:
                toan = float(input("Điểm Toán mới: "))
                ly = float(input("Điểm Lý mới: "))
                hoa = float(input("Điểm Hóa mới: "))
            except:
                print(" Điểm phải là số.")
                return

            if not all(0 <= d <= 10 for d in [toan, ly, hoa]):
                print(" Điểm phải từ 0–10.")
                return

            sv["diem_toan"] = toan
            sv["diem_ly"] = ly
            sv["diem_hoa"] = hoa
            sv["diem_tb"] = round((toan + ly + hoa) / 3, 2)
            sv["xep_loai"] = xep_loai(sv["diem_tb"])

            print(" Cập nhật thành công!")
            return

    print(" Không tìm thấy SV.")

# 6. XÓA
def xoa_sv(ds):
    ma = input("Nhập mã SV cần xóa: ")

    for sv in ds:
        if sv["id"] == ma:
            cf = input("Chắc chắn xóa? (y/n): ")
            if cf.lower() == "y":
                ds.remove(sv)
                print(" Đã xóa.")
            else:
                print(" Hủy xóa.")
            return

    print(" Không tìm thấy SV.")

# 7. TÌM KIẾM
def tim_kiem(ds):
    key = input("Nhập tên hoặc mã: ").lower()

    kq = [
        sv for sv in ds
        if key in sv["ten"].lower() or key == sv["id"].lower()
    ]

    if not kq:
        print(" Không tìm thấy.")
        return

    hien_thi(kq)

# 8. SẮP XẾP
def sap_xep(ds):
    print("1. Sắp xếp điểm TB giảm dần")
    print("2. Sắp xếp tên A-Z")
    chon = input("Chọn: ")

    if chon == "1":
        ds.sort(key=lambda x: x["diem_tb"], reverse=True)
    elif chon == "2":
        ds.sort(key=lambda x: x["ten"])
    else:
        print(" Lựa chọn sai.")
        return

    print(" Đã sắp xếp!")

# 9. THỐNG KÊ
def thong_ke(ds):
    tk = {"Giỏi": 0, "Khá": 0, "Trung Bình": 0, "Yếu": 0}

    for sv in ds:
        tk[sv["xep_loai"]] += 1

    print("\n THỐNG KÊ:")
    for loai, sl in tk.items():
        print(f"{loai:<12}: {sl}")

    return tk

# 10. VẼ BIỂU ĐỒ
def ve_bieu_do(ds):
    tk = thong_ke(ds)
    labels = list(tk.keys())
    values = list(tk.values())

    plt.figure(figsize=(6, 6))
    plt.pie(values, labels=labels, autopct="%.1f%%")
    plt.title("Biểu đồ xếp loại")
    plt.show()

# MENU CHÍNH
def main():
    ds = load_data()

    while True:
        print("\n===== MENU =====")
        print("1. Hiển thị danh sách")
        print("2. Thêm sinh viên")
        print("3. Cập nhật thông tin")
        print("4. Xóa sinh viên")
        print("5. Tìm kiếm")
        print("6. Sắp xếp")
        print("7. Thống kê")
        print("8. Vẽ biểu đồ")
        print("9. Lưu JSON")
        print("10. Thoát")

        chon = input("Chọn: ")

        if chon == "1": hien_thi(ds)
        elif chon == "2": them_sv(ds)
        elif chon == "3": cap_nhat(ds)
        elif chon == "4": xoa_sv(ds)
        elif chon == "5": tim_kiem(ds)
        elif chon == "6": sap_xep(ds)
        elif chon == "7": thong_ke(ds)
        elif chon == "8": ve_bieu_do(ds)
        elif chon == "9":
            save_data(ds)
            print(" Đã lưu JSON.")
        elif chon == "10":
            save_data(ds)
            print(" Đã lưu và thoát.")
            break
        else:
            print(" Lựa chọn sai.")

main()
