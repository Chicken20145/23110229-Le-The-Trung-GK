import random
import os

print("TRÒ CHƠI ĐOÁN SỐ")
print("Máy đã chọn ngẫu nhiên 1 số từ 1 đến 100.")
print("Bạn có tối đa 7 lượt để đoán trúng.")

# Máy chọn số ngẫu nhiên
so_may_chon = random.randint(1, 100)

# Tính năng gợi ý 
if so_may_chon % 2 == 0:
    print(" Gợi ý nhỏ cho bạn: Số cần tìm là số CHẴN.")
else:
    print(" Gợi ý nhỏ cho bạn: Số cần tìm là số LẺ.")

# Thêm gợi ý khác
if so_may_chon % 5 == 0:
    print(" Gợi ý thêm: Số cần tìm chia hết cho 5.")
else:
    print(" Gợi ý thêm: Số cần tìm không chia hết cho 5.")


# Đọc kỷ lục cũ từ file trong thư mục project
thu_muc_project = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(thu_muc_project, "highscore.txt")

ky_luc_hien_tai = 999  
try:
    with open(file_path, "r", encoding="utf-8") as f:
        ky_luc_hien_tai = int(f.read().strip())
    print(f" Kỷ lục cao nhất hiện tại: {ky_luc_hien_tai} lần đoán.")
except FileNotFoundError:
    print(" Chưa có kỷ lục nào được ghi nhận. Hãy là người đầu tiên.")


# Vòng lặp chính của trò chơi 
luot_doan = 1
chien_thang = False

while luot_doan <= 7:
    try:
        so_nguoi_doan = int(input(f"\n[Lượt {luot_doan}/7] Nhập số bạn đoán: "))
    except ValueError:
        print("Lỗi: Vui lòng nhập một số nguyên!")
        continue 
        
    # Kiểm tra và phản hồi Lớn hơn/Nhỏ hơn với gợi ý khoảng cách
    khoang_cach = abs(so_nguoi_doan - so_may_chon)
    if so_nguoi_doan == so_may_chon:
        print(f"\n CHÚC MỪNG! Bạn đã đoán đúng số {so_may_chon}!")
        chien_thang = True
        break 
    elif so_nguoi_doan < so_may_chon:
        if khoang_cach > 20:
            print("=> Sai rồi. Số cần tìm LỚN HƠN nhiều!")
        else:
            print("=> Sai rồi. Số cần tìm LỚN HƠN một chút.")
    else:
        if khoang_cach > 20:
            print("=> Sai rồi. Số cần tìm NHỎ HƠN nhiều!")
        else:
            print("=> Sai rồi. Số cần tìm NHỎ HƠN một chút.")
        
    luot_doan += 1 

# Xử lý kết quả và lưu kỷ lục vào file 
if chien_thang:
    if luot_doan < ky_luc_hien_tai:
        print(f" TUYỆT VỜI! Bạn đã lập kỷ lục mới với {luot_doan} lần đoán!")
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(str(luot_doan))
        # Mở file kỷ lục
        os.startfile(file_path)
    else:
        print(f"Kỷ lục hiện tại vẫn là {ky_luc_hien_tai} lượt.")
else:
    print(f"\n GAME OVER! Bạn đã hết 7 lượt đoán.")
    print(f"Số bí mật của máy tính là: {so_may_chon}")
    # Mở file kỷ lục nếu tồn tại
    if os.path.exists(file_path):
        os.startfile(file_path)