# print (" --- HỆ THỐNG GỬI EMAIL THƯỞNG TẾT --- ")

# # Vòng Lặp chạy đúng 3 Lần cho 3 nhân viên
# for employee_number in range(1, 4):
#     print(" --- Đang xử lý nhân viên số", employee_number, " --- ")

#     # Yêu cầu kế toán nhập dữ liệu
#     working_days = int(input ("Nhập số ngày công trong tháng: "))

#     # Kiểm tra diều kiện
#     if working_days == 0:
#         print ("CANH BAO: Nhân viên nghỉ cả tháng. Không xét duyệt thưởng.")

#     bonus_amount = working_days * 200000
#     print("-> Đã gui Email: Chúc mung nhận dược", bonus_amount, "VNĐ tiền thưởng!")
#     print("------------------------------------------\n")

#     print ("Đã hoàn tất qua trình duyệt thưởng cho 3 nhân viên!")

# Dò luồng thực thi của chương trình (trace code) khi nhập số ngày công = 0.
# luồng thực thi vẫn chạy xuống phần tính thưởng và gửi email dù đã cảnh báo 

# Giải thích tại sao hệ thống vẫn tiếp tục chạy xuống phần tính thưởng và gửi email dù đã vào nhánh cảnh báo.
# vì không có lệnh điều kiện ngăn luồng thực thi 

# Chỉ ra vấn đề liên quan đến cấu trúc điều kiện trong vòng lặp.
# dùng `continue`để ngăn luồng thực thi 

# sửa code 
print (" --- HỆ THỐNG GỬI EMAIL THƯỞNG TẾT --- ")

for employee_number in range(1, 4):
    print(" --- Đang xử lý nhân viên số", employee_number, " --- ")

    working_days = int(input ("Nhập số ngày công trong tháng: "))

    if working_days == 0:
        print ("CẢNH BÁO: Nhân viên nghỉ cả tháng. Không xét duyệt thưởng.")
        continue

    bonus_amount = working_days * 200000
    print("-> Đã gửi Email: Chúc mừng nhận được", bonus_amount, "VNĐ tiền thưởng!")
    print("------------------------------------------\n")

    print("Đã hoàn tất quá trình duyệt thưởng cho 3 nhân viên!")