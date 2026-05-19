print(' --- HỆ THỐNG KHỞI TẠO HỒ SƠ NHÂN SỰ ---')

for employee_number in range(1, 4):
    print('--- Nhập thông tin nhân viên số', employee_number, '---')
    employee_id = input("Nhập mã nhân viên: ").strip()
    name = input("Nhập tên nhân viên: ").strip()
    department = input("Nhập phòng ban công tác: ").strip()

    if not employee_id or not name or not department:
        print("[Cảnh báo] Dữ liệu tên hoặc mã không hợp lệ! Hủy bỏ tạo hồ sơ cho nhân viên này.")
    else:
        print(' --- PHIẾU HỒ SƠ NHÂN VIÊN --- ')
        print('Mã nhân viên:', employee_id)
        print('Tên nhân viên:', name)
        print('Phòng ban:', department)
        print('Hồ sơ nhân viên đã được tạo thành công!')

print("Đã hoàn tất quá trình khởi tạo hồ sơ cho 3 nhân viên!")