# Dataset orders:
orders = [
    {"id": "DH01", "name": "iPhone 15 Pro Max",     "price": 32000000},
    {"id": "DH02", "name": "Tai nghe AirPods Pro",  "price": 5500000},
    {"id": "DH03", "name": "MacBook Pro M3 Max",    "price": 65000000},
    {"id": "DH04", "name": "Chuot khong day",       "price": 450000},
    {"id": "DH05", "name": "Samsung Galaxy S24",    "price": 22000000}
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