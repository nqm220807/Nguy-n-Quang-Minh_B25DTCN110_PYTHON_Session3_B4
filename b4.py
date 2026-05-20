print("=== HỆ THỐNG KHAI BÁO NHÂN SỰ MỚI ===")

while True:
    so_luong_nhan_su = int(input("Vui lòng nhập số lượng nhân sự mới trong tháng này: "))
    
    # Kiểm tra điều kiện
    if so_luong_nhan_su > 0:
        print("Ghi nhận thành công! Số nhân sự mới là:", so_luong_nhan_su)
        break   
    
    else:
        print("[LỖI] Số lượng không hợp lệ! Vui lòng nhập số lớn hơn 0.")