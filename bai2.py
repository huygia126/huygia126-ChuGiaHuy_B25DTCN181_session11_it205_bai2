# (1) Phân tích lỗi
# Dictionary employee gồm những key nào?
# Gồm các key: "employee_id", "full_name", "department", "status"

# Vì sao dòng sau gây lỗi?
# employee_id = employee[0]
# Vì dictionary không hỗ trợ truy cập bằng index, chỉ truy cập được bằng key

# Dictionary có truy cập phần tử bằng index giống list không?
# Không. Dictionary truy cập bằng key (tên trường), không phải bằng index

# Muốn lấy mã nhân viên "NV001", cần viết lệnh như thế nào?
# employee_id = employee["employee_id"]

# Vì sao dòng sau gây lỗi?
# full_name = employee["name"]
# Vì key "name" không tồn tại trong dictionary, gây lỗi KeyError

# Key đúng để lấy họ tên nhân viên là gì?
# Key "full_name"

# Vì sao dòng sau chưa cập nhật đúng trạng thái nhân viên?
# employee["employee_status"] = "official"
# Vì key "employee_status" khác với key gốc "status", tạo ra key mới thay vì cập nhật key cũ

# Muốn cập nhật trạng thái nhân viên, cần dùng key nào?
# Key "status"

# Vì sao dòng sau gây lỗi?
# employee.append("base_salary", 15000000)
# Vì dictionary không có phương thức append(); append() chỉ dùng cho list

# Dictionary có phương thức append() không?
# Không

# Muốn thêm lương cơ bản base_salary bằng 15000000, cần viết lệnh như thế nào?
# employee["base_salary"] = 15000000

# Vì sao dòng sau gây lỗi?
# del employee["team"]
# Vì key "team" không tồn tại trong dictionary

# Muốn xóa thông tin phòng ban, cần dùng key nào?
# Key "department"

# (2) Sửa lỗi
employee = {
    "employee_id": "NV001",
    "full_name": "Nguyễn Văn An",
    "department": "Python Backend",
    "status": "probation"
}

employee_id = employee["employee_id"]
full_name = employee["full_name"]
employee["status"] = "official"
employee["base_salary"] = 15000000
del employee["department"]

print("Mã nhân viên:", employee_id)
print("Họ tên nhân viên:", full_name)
print("Thông tin nhân viên sau xử lý:", employee)