patient_age = int(input("Nhập tuổi bệnh nhân: "))
blood_pressure = float(input("Nhập huyết áp tâm thu: "))
blood_sugar = int(input("Nhập đường huyết: "))

# if (blood_sugar > 0 and blood_sugar < 150) and patient_age < 75 and (blood_pressure > 90 and blood_pressure < 140):
#     print ("ĐỦ ĐIỀU KIỆN PHẪU THUẬT")
# else:
#     print ("TỪ CHỐI PHẪU THUẬT")

if blood_sugar > 0 and blood_sugar < 150:
    if patient_age < 75:
        if blood_pressure > 90 and blood_pressure < 140:
            print ("ĐỦ ĐIỀU KIỆN PHẪU THUẬT")
else:
    print ("TỪ CHỐI PHẪU THUẬT")


# BẢNG SO SÁNH:
# Độ ngắn gọn của code: GIẢI PHÁP 1 NGẮN HƠN SO VỚI GIẢI PHÁP 2
# Độ phức tạp khi đọc code (thụt lề): GIẢI PHÁP 2 THỤT LỀ NHIỀU HƠN NHƯNG DỄ ĐỌC HƠN
# Trải nghiệm người dùng & Giá trị y khoa (thông báo lỗi chi tiết hay chung chung): CHUNG CHUNG
# TÔI CHỌN GIẢI PHÁP 2
