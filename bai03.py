

# (1) PHÂN TÍCH & THIẾT KẾ GIẢI PHÁP
# Input: Họ tên (chuỗi), Tuổi (số nguyên)
# Output: Phiếu khám bệnh điện tử gồm Tên, Tuổi, Kết quả phân luồng
# Edge cases: 
#   - Tên bỏ trống hoặc chỉ toàn khoảng trắng
#   - Tuổi âm hoặc > 150
# Quy tắc phân luồng:
#   - Tuổi < 6: ƯU TIÊN Bệnh nhi
#   - Tuổi >= 80: ƯU TIÊN Người cao tuổi
#   - Tuổi từ 6 đến 79: KHÁM THƯỜNG
# Thuật toán tổng quát:
#   1. Nhập dữ liệu
#   2. Kiểm tra lỗi (Tên rỗng, Tuổi ngoài phạm vi)
#   3. Nếu lỗi → In cảnh báo và kết thúc
#   4. Nếu hợp lệ → Phân luồng bằng if-elif-else
#   5. In phiếu khám bệnh điện tử

#triển kahi code
patient_name = input("Nhập họ và tên bệnh nhân: ").strip()
patient_age_input = input("Nhập tuổi bệnh nhân: ")

if not patient_age_input.isdigit():
    print("LỖI: Tuổi phải là số nguyên dương!")
    exit()

patient_age = int(patient_age_input)

if not patient_name:
    print("LỖI: Tên không hợp lệ hoặc bỏ trống!")
    exit()

if patient_age < 0 or patient_age > 150:
    # Nếu tuổi âm hoặc quá lớn → báo lỗi
    print("LỖI: Tuổi nằm ngoài phạm vi con người (0-150)!")
    exit()

if patient_age < 6:
    triage_result = "ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám Nhi."
elif patient_age >= 80:
    triage_result = "ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám Lão khoa."
else:
    triage_result = "KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh."

print("\n---- PHIẾU KHÁM BỆNH ĐIỆN TỬ ----")
print(f"Họ và tên: {patient_name}")
print(f"Tuổi: {patient_age}")
print(f"Kết quả phân luồng: {triage_result}")
