# Input: Lựa chọn chức năng từ menu (1-5), mã sản phẩm, số lượng mua hoặc số lượng nhập thêm.
# Output: Danh sách sản phẩm kèm trạng thái tồn kho, hóa đơn bán hàng, số lượng tồn kho mới sau khi nhập, hoặc báo cáo doanh thu chi tiết (gồm tổng doanh thu và sản phẩm bán chạy nhất).
# Giải pháp xử lý các Edge Cases:Dùng vòng lặp while True kết hợp if-elif-else để quản lý menu và bẫy lỗi lựa chọn sai.Chuẩn hóa mã sản phẩm bằng .strip().upper().
# Kiểm tra sự tồn tại của sản phẩm bằng vòng lặp quét qua danh sách.Kiểm tra tính hợp lệ của số lượng nhập vào bằng .isdigit() để đảm bảo là số nguyên dương $> 0$.
# So sánh số lượng mua với số lượng tồn kho của sản phẩm trước khi thực hiện trừ kho và tăng số lượng đã bán.


product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7
    }
]

while True:
    print("\n===== HỆ THỐNG VẬN HÀNH CỬA HÀNG YODY =====")
    print("1. Hiển thị danh sách sản phẩm và cảnh báo tồn kho")
    print("2. Bán sản phẩm cho khách hàng")
    print("3. Nhập thêm hàng vào kho")
    print("4. Xem báo cáo doanh thu")
    print("5. Thoát chương trình")
    
    choice = input("Lựa chọn của bạn: ").strip()
    
    if choice == "1":
        if not product_list:
            print("Danh sách sản phẩm hiện đang trống.")
        else:
            print("Danh sách sản phẩm hiện tại:")
            for i, p in enumerate(product_list, 1):
                if p["quantity"] == 0:
                    status = "Hết hàng"
                elif p["quantity"] <= 5:
                    status = "Sắp hết hàng"
                else:
                    status = "Còn hàng"
                print(f"{i}. Mã SP: {p['product_id']} | Tên: {p['product_name']} | Giá: {p['price']} | Tồn kho: {p['quantity']} | Đã bán: {p['sold']} | Trạng thái: {status}")
                
    elif choice == "2":
        p_id = input("Nhập mã sản phẩm khách muốn mua: ").strip().upper()
        
        target_product = None
        for p in product_list:
            if p["product_id"] == p_id:
                target_product = p
                break
                
        if not target_product:
            print("Không tìm thấy sản phẩm cần bán/Nhập kho")
            continue
            
        qty_raw = input("Nhập số lượng khách mua: ").strip()
        if not qty_raw.isdigit() or int(qty_raw) <= 0:
            print("Số lượng mua/Nhập kho không hợp lệ")
            continue
            
        qty = int(qty_raw)
        if qty > target_product["quantity"]:
            print("Số lượng trong kho không đủ để bán")
            continue
            
        target_product["quantity"] -= qty
        target_product["sold"] += qty
        total_payment = qty * target_product["price"]
        print(f"Bán hàng thành công! Số tiền khách cần thanh toán: {total_payment}")
        
    elif choice == "3":
        p_id = input("Nhập mã sản phẩm cần nhập thêm: ").strip().upper()
        
        target_product = None
        for p in product_list:
            if p["product_id"] == p_id:
                target_product = p
                break
                
        if not target_product:
            print("Không tìm thấy sản phẩm cần bán/Nhập kho")
            continue
            
        qty_raw = input("Nhập số lượng nhập thêm: ").strip()
        if not qty_raw.isdigit() or int(qty_raw) <= 0:
            print("Số lượng mua/Nhập kho không hợp lệ")
            continue
            
        qty = int(qty_raw)
        target_product["quantity"] += qty
        print("Nhập thêm hàng vào kho thành công!")
        
    elif choice == "4":
        total_revenue = 0
        has_sales = False
        max_sold = -1
        best_sellers = []
        
        for p in product_list:
            if p["sold"] > 0:
                has_sales = True
            if p["sold"] > max_sold:
                max_sold = p["sold"]
                
        if not has_sales:
            print("Chưa có doanh thu phát sinh.")
        else:
            print("\n===== BÁO CÁO DOANH THU CỬA HÀNG YODY =====")
            for i, p in enumerate(product_list, 1):
                revenue = p["price"] * p["sold"]
                total_revenue += revenue
                print(f"{i}. {p['product_name']} | Đã bán: {p['sold']} | Doanh thu: {revenue}")
                if p["sold"] == max_sold and max_sold > 0:
                    best_sellers.append(p["product_name"])
                    
            print(f"\nTổng doanh thu: {total_revenue}")
            print(f"Sản phẩm bán chạy nhất: {', '.join(best_sellers)}")
            
    elif choice == "5":
        print("Thoát chương trình.")
        break
        
    else:
        print('"Lựa chọn không hợp lệ", vui lòng nhập lại!')