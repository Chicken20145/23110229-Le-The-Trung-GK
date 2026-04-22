def chuan_hoa_ten(ten):

    cac_tu = [tu.capitalize() for tu in ten.split()]
    return " ".join(cac_tu)

def sap_xep_danh_sach(danh_sach):

    danh_sach_chuan_hoa = [chuan_hoa_ten(ten) for ten in danh_sach]
    danh_sach_chuan_hoa.sort(key=lambda x: x.split()[-1])
    return danh_sach_chuan_hoa

def nhap_danh_sach():

    danh_sach = []
    
    while True:
        while True:
            ten = input(f"Nhập họ tên khách hàng thứ {len(danh_sach) + 1}: ").strip()
            
            if ten == "":
                print("Lỗi: Tên không được để trống. Vui lòng nhập lại!")
            elif not ten.replace(" ", "").isalpha():
                print("Lỗi: Họ tên chỉ được chứa chữ cái. Vui lòng nhập lại!")
            else:
                break
                
        danh_sach.append(ten)
        
        lua_chon = input("Bạn có muốn nhập tiếp không (y/n)? ").strip().lower()
        if lua_chon != 'y':
            break 
        
    return danh_sach

def main():
    danh_sach_goc = nhap_danh_sach()
    
    if not danh_sach_goc:
        print("\nDanh sách trống. Chương trình kết thúc.")
        return

    print("\n--- Danh sách bạn vừa nhập (Chưa chuẩn hóa) ---")
    for ten in danh_sach_goc:
        print(f"'{ten}'")
        
    danh_sach_ket_qua = sap_xep_danh_sach(danh_sach_goc)
    
    print("\n Danh sách đã chuẩn hóa và sắp xếp theo Tên:")
    for ten in danh_sach_ket_qua:
        print(f"'{ten}'")

if __name__ == "__main__":
    main()