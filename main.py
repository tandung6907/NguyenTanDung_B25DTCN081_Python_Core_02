# Dataset orders:
orders = [
    {"id": "DH01", "name": "iPhone 15 Pro Max",     "price": 32000000},
    {"id": "DH02", "name": "Tai nghe AirPods Pro",  "price": 5500000},
    {"id": "DH03", "name": "MacBook Pro M3 Max",    "price": 65000000},
    {"id": "DH04", "name": "Chuot khong day",       "price": 450000},
    {"id": "DH05", "name": "Samsung Galaxy S24",    "price": 22000000}
]

students = [
    {
        "id": "SV01",
        "name": "  Nguyen Van An  ",
        "email": "  an.nguyen@rikkei.edu.vn ",
        "phone": " 0987654321 "
    },
    {
        "id": "SV02",
        "name": " Tran Thi Bich ",
        "email": " bich_gmail.com ",
        "phone": " 0912345678 "
    },
    {
        "id": "SV03",
        "name": " Le Hoang Cuong ",
        "email": " cuong@gmail.com ",
        "phone": " 09876abcde "
    },
    {
        "id": "SV04",
        "name": " Pham Minh Dung ",
        "email": " dung@gmail.com ",
        "phone": " 0355667788 "
    }
]

""" 
2. BÀI 1: THỐNG KÊ ĐƠN HÀNG & CẢNH BÁO TẢI TRỌNG (15 - 20 PHÚT)
Yêu cầu bài tập:
1. Tính tổng doanh thu toàn bộ đơn hàng trong ngày.
2. Đếm số lượng đơn hàng có giá trị VIP (>= 15,000,000 VND).
3. Tìm đơn hàng có giá trị cao nhất và thấp nhất chỉ bằng 1 vòng lặp duy nhất (Single Pass).
4. Sử dụng Tư duy Cắm Cờ (Flag is_suspicious = False): Nếu có đơn hàng > 50,000,000 VND, bật cờ True.
"""

total_revenue = 0;
VIP_products = 0;
max_value_prd = orders[0]
min_value_prd = orders[0]
is_suspicious = False
disk_prd = None

for prd in orders:
    total_revenue += prd["price"]
    if prd["price"] >= 15_000_000:
        VIP_products += 1

    if prd["price"] > max_value_prd["price"]:
        max_value_prd = prd
    if prd["price"] < min_value_prd["price"]:
        min_value_prd = prd

    if prd["price"] > 50_000_000:
        is_suspicious = True
        disk_prd = prd


print("===   BÁO CÁO   ===")
print(f"Tong doanh thu: {total_revenue:,}")
print(f"So don hang VIP (>= 15tr): {VIP_products}")
print(f"Don hang gia tri CAO NHAT: {max_value_prd["id"]} - {max_value_prd["name"]} ({max_value_prd["price"]:,})")
print(f"Don hang gia tri THAP NHAT: {min_value_prd["id"]} - {min_value_prd["name"]} ({min_value_prd["price"]:,})")
if is_suspicious:
    print(f"CANH BAO RUI RO: Phat hien don {disk_prd["id"]} co gia tri {disk_prd["price"]:,} > 50tr!")
else:
    print("Khong co mat hang nao co gia tri vuot 50,000,000!")
print(f"KET LUAN CAM CO: Co is_suspicious = {is_suspicious}")


""" 
3. BÀI 2: CHUẨN HÓA & VALIDATE HỒ SƠ SINH VIÊN (15 - 20 PHÚT)
Yêu cầu bài tập:
1. Dùng .strip() làm sạch khoảng trắng ở tên, email, phone.
2. Validate Email: Phải chứa đúng 1 ký tự '@' và kết thúc bằng '.com' hoặc '.edu.vn'.
3. Validate SĐT: Phải có đúng 10 chữ số, bắt đầu bằng '0', và chứa toàn chữ số.
"""
for student in students:
    student["name"] = student["name"].strip()
    student["email"] = student["email"].strip()
    student["phone"] = student["phone"].strip()

    error = []

    # 2. Validate Email
    if student["email"].count("@") != 1:
        error.append("Thiếu @")

    elif not (
        student["email"].endswith(".com")
        or student["email"].endswith(".edu.vn")
    ):
        error.append("Email phải kết thúc bằng .com hoặc .edu.vn")

    # 3. Validate SĐT
    phone = student["phone"]

    if not phone.isdigit():
        error.append("SDT phải là số nguyên")

    elif len(phone) != 10:
        error.append("SDT không đủ 10 số")

    elif not phone.startswith("0"):
        error.append("SDT không bắt đầu bằng 0")

    # In kết quả
    if len(error) == 0:
        print(
            f"[{student['id']}] {student['name']} | "
            f"Email: {student['email']} | "
            f"SDT: {student['phone']} -> HỒ SƠ HỢP LỆ"
        )
    else:
        print(
            f"[{student['id']}] {student['name']} | "
            f"Email: {student['email']} | "
            f"SDT: {student['phone']} -> KHÔNG HỢP LỆ ({', '.join(error)})"
        )