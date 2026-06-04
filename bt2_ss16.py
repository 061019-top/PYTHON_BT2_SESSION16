# Danh sách thuốc ngày hôm qua (Lịch sử bệnh án cần giữ nguyên)
yesterday_prescription = ["Panadol", "Vitamin C", "Amoxicillin"]

# Hàm tạo và cập nhật đơn thuốc cho ngày mới
def update_prescription(old_prescription):
    # Dùng .copy() để tạo một bản sao độc lập ở vùng nhớ mới
    new_prescription = old_prescription.copy()
    
    # Gán đè chuỗi mới vào vị trí index 0
    new_prescription[0] = new_prescription[0].replace("Panadol", "Paracetamol")
    
    # Thêm thuốc mới cho ngày hôm nay (Lúc này chỉ tác động lên bản sao)
    new_prescription.append("Oresol")
    
    return new_prescription
    
# Hệ thống chạy cấp thuốc cho ngày hôm nay
today_prescription = update_prescription(yesterday_prescription)

print("Đơn thuốc hôm qua:", yesterday_prescription)
print("Đơn thuốc hôm nay:", today_prescription)