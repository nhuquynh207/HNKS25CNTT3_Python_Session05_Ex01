branch_count = int(input("Nhập sô lượng chi nhánh: "))
month_count = 3

for month in range(1, month_count + 1):
    for branch in range(1, branch_count + 1):
        revenue = int(
            input(f"Nhập doanh thu Chi nhánh {branch}, tháng {month}: ")

)

for month in range(1, month_count + 1):
    for branch in range(1, branch_count + 1):
        print(f"Chi nhánh {branch}, thang {month}: "f"{revenue} trieu đong")

# (1) Phân tích lỗi

# Chương trình hiện tại đang duyệt dữ liệu theo thứ tự:

# Duyệt từng tháng
#     Trong mỗi tháng duyệt từng chi nhánh
# Điều này làm báo cáo hiển thị theo nhóm tháng thay vì nhóm chi nhánh.

# Theo yêu cầu nghiệp vụ:
# Vòng lặp ngoài phải duyệt theo chi nhánh
# Vòng lặp trong phải duyệt theo tháng

# (2):Sửa code
branch_count = int(input("Nhập số lượng chi nhánh: "))
month_count = 3
revenues = []
for branch in range(1, branch_count + 1):
    branch_data = []
    for month in range(1, month_count + 1):
        revenue = int(
            input(f"Nhập doanh thu Chi nhánh {branch}, tháng {month}: ")
        )
        branch_data.append(revenue)
    revenues.append(branch_data)
print("\n===== BÁO CÁO DOANH THU =====")
for branch in range(1, branch_count + 1):
    print(f"\nChi nhánh {branch}:")
    for month in range(1, month_count + 1):
        print(
            f"Tháng {month}: "
            f"{revenues[branch - 1][month - 1]} triệu đồng"
        )