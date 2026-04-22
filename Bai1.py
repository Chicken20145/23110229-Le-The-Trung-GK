import os

def nhap_chi_tieu():
    chi_tieu = []
    while True:
        while True:
            ten = input("Nhập tên món hàng: ").strip() 
            
            if ten == "":
                print("Lỗi: Tên món hàng không được để trống. Vui lòng nhập lại!")
            elif ten.isdigit():
                print("Lỗi: Tên món hàng không thể chỉ chứa các con số. Vui lòng nhập lại!")
            else:
                break
        
        while True:
            try:
                gia = float(input(f"Nhập giá tiền cho '{ten}': "))
                if gia < 0:
                    print("Lỗi: Giá tiền không thể là số âm. Vui lòng nhập lại!")
                    continue 
                break 
            except ValueError:
                print("Lỗi: Giá tiền bắt buộc phải là một con số. Vui lòng nhập lại!")
        chi_tieu.append((ten, gia))
        lua_chon = input("Thêm món hàng khác? (y/n): ").strip().lower()
        if lua_chon != 'y':
            break        
    return chi_tieu

def main():
    chi_tieu = nhap_chi_tieu()

    if not chi_tieu:
        print("Danh sách chi tiêu trống. Không có file nào được tạo.")
        return

    tong = 0.0
    gia_cao_nhat = 0.0
    mon_cao_nhat = ""
    
    for ten, gia in chi_tieu:
        tong += gia
        if gia > gia_cao_nhat:
            gia_cao_nhat = gia
            mon_cao_nhat = ten
    try:
        base_dir = os.path.dirname(__file__)
    except NameError:
        base_dir = os.getcwd()
        
    file_path = os.path.join(base_dir, "expenses.txt")
    
    with open(file_path, "w", encoding="utf-8") as file:
        file.write("--- DANH SÁCH CHI TIÊU ---\n")
        for ten, gia in chi_tieu:
            file.write(f"- {ten}: {gia:,.0f} VND\n")
        
        file.write("-" * 25 + "\n")
        file.write(f"Tổng cộng: {tong:,.0f} VND\n")
        
        if mon_cao_nhat:
            file.write(f"Món hàng đắt nhất: {mon_cao_nhat} ({gia_cao_nhat:,.0f} VND)\n")
    
    print(f"\n Kết quả được lưu tại file:\n{file_path}")

if __name__ == "__main__":
    main()