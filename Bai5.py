import matplotlib.pyplot as plt

def main():

    so_luong_ban = {'Laptop': 10, 'Mouse': 50, 'Keyboard': 30}

    bang_gia = {
        'Laptop': 15000000,   
        'Mouse': 200000,      
        'Keyboard': 500000    
    }

    tong_doanh_thu = 0
    
    for san_pham, so_luong in so_luong_ban.items():

        gia = bang_gia.get(san_pham, 0) 
        
        doanh_thu_mon = so_luong * gia
        tong_doanh_thu += doanh_thu_mon
        

        print(f"- {san_pham.ljust(10)}: {so_luong:2} cái x {gia:>10,.0f} đ = {doanh_thu_mon:>12,.0f} VNĐ")
        
    print("-" * 55)
    print(f" TỔNG DOANH THU TOÀN BỘ ĐƠN: {tong_doanh_thu:,.0f} VNĐ\n")

    print("Đang tạo biểu đồ trực quan hóa... (Vui lòng kiểm tra cửa sổ mới)")

    danh_sach_san_pham = list(so_luong_ban.keys())
    danh_sach_so_luong = list(so_luong_ban.values())

    plt.figure(figsize=(8, 5))
    
    plt.bar(danh_sach_san_pham, danh_sach_so_luong, color=['#4C72B0', '#55A868', '#C44E52'])
    
    plt.title("Thống Kê Số Lượng Sản Phẩm Đã Bán", fontsize=14, fontweight='bold', pad=15)
    plt.xlabel("Tên Sản Phẩm", fontsize=12, labelpad=10)
    plt.ylabel("Số Lượng (Cái)", fontsize=12, labelpad=10)
    
    for i in range(len(danh_sach_san_pham)):
        plt.text(i, danh_sach_so_luong[i] + 1, str(danh_sach_so_luong[i]), 
                 ha='center', va='bottom', fontsize=11, fontweight='bold')
                 
    plt.ylim(0, max(danh_sach_so_luong) + 10)

    plt.grid(axis='y', linestyle='--', alpha=0.7)

    plt.show()

if __name__ == "__main__":
    main()