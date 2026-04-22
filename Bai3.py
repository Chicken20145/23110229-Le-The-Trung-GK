def nhap_so(prompt):

    while True:
        try:
            gia_tri = float(input(prompt))
            return gia_tri
        except ValueError:
            print(" Lỗi: Dữ liệu nhập vào phải là một con số. Vui lòng thử lại!\n")

def doi_c_sang_f():
    print("\n--- CHUYỂN ĐỔI ĐỘ C SANG ĐỘ F ---")
    c = nhap_so("Nhập nhiệt độ (độ C): ")
    f = (c * 9/5) + 32
    print(f" Kết quả: {c}°C = {f:.2f}°F\n")

def doi_f_sang_c():
    print("\n--- CHUYỂN ĐỔI ĐỘ F SANG ĐỘ C ---")
    f = nhap_so("Nhập nhiệt độ (độ F): ")
    c = (f - 32) * 5/9
    print(f" Kết quả: {f}°F = {c:.2f}°C\n")

def doi_usd_sang_vnd():
    print("\n--- CHUYỂN ĐỔI USD SANG VND ---")
    while True:
        usd = nhap_so("Nhập số tiền (USD): ")
        if usd < 0:
            print(" Lỗi: Số tiền không thể là số âm. Vui lòng nhập lại!")
        else:
            break
            
    while True:
        ty_gia = nhap_so("Nhập tỷ giá hiện tại (1 USD = ? VND): ")
        if ty_gia <= 0:
            print(" Lỗi: Tỷ giá phải lớn hơn 0. Vui lòng nhập lại!")
        else:
            break
            
    vnd = usd * ty_gia
    print(f" Kết quả: {usd:,.2f} USD = {vnd:,.0f} VND (Theo tỷ giá {ty_gia:,.0f})\n")

def doi_vnd_sang_usd():
    print("\n--- CHUYỂN ĐỔI VND SANG USD ---")
    while True:
        vnd = nhap_so("Nhập số tiền (VND): ")
        if vnd < 0:
            print(" Lỗi: Số tiền không thể là số âm. Vui lòng nhập lại!")
        else:
            break
            
    while True:
        ty_gia = nhap_so("Nhập tỷ giá hiện tại (1 USD = ? VND): ")
        if ty_gia <= 0:
            print(" Lỗi: Tỷ giá phải lớn hơn 0. Vui lòng nhập lại!")
        else:
            break
            
    usd = vnd / ty_gia
    print(f" Kết quả: {vnd:,.0f} VND = {usd:,.2f} USD (Theo tỷ giá {ty_gia:,.0f})\n")

def main():
    while True:
        print("1. Chuyển đổi từ độ C sang độ F")
        print("2. Chuyển đổi từ độ F sang độ C")
        print("3. Chuyển đổi từ USD sang VND")
        print("4. Chuyển đổi từ VND sang USD") 
        print("5. Thoát chương trình")         
        
        lua_chon = input("Vui lòng chọn chức năng (1-5): ").strip()
        
        if lua_chon == '1':
            doi_c_sang_f()
        elif lua_chon == '2':
            doi_f_sang_c()
        elif lua_chon == '3':
            doi_usd_sang_vnd()
        elif lua_chon == '4':
            doi_vnd_sang_usd()
        elif lua_chon == '5':
            break
        else:
            print(" Lỗi: Lựa chọn không hợp lệ. Vui lòng nhập một số từ 1 đến 5.\n")

if __name__ == "__main__":
    main()