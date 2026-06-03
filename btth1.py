
inventory_stock = 100
total_revenue = 0.0
def add_stock():
    print("------ NHẬP HÀNG ------")
    
    global inventory_stock
    while True:
        amount = input("Nhập số lượng muốn thêm : ")

        try: 
            amount= int(amount)
            if amount >0 :
                inventory_stock += amount 
                print(f"Đã nhập thành công {amount} sản phẩm")
                print(f"Tồn kho hiện tại: {inventory_stock}")
                break
            else :
                print("Số lượng không được <0 !")
                continue
        except ValueError:
                print("LỖI KIỂU DỰ LIỆU CỦA SỐ LƯỢNG!!!")
    return inventory_stock

#  hàm kiểm tra số lượng
def  process_sale(quantity):
    global inventory_stock
     
    if quantity > inventory_stock:
        return False
    else:
        return True
def calculate_bill(quantity, price):
    subtotal = quantity * price  # Tạm tính

    discount = 0  # giá sau giảm 
    if subtotal >= 1000:
        discount = subtotal * 0.10

    total_after_discount = subtotal - discount

    vat = total_after_discount * 0.08

    final_total = total_after_discount + vat

    return subtotal, discount, vat, final_total
    
def sell_products():
    global inventory_stock, total_revenue
    print("\n------ BÁN HÀNG ------")
    while True:
        quantity= input("Nhập số lượng muốn bán : ")
        price = input("Nhập giá sản phẩm")
        try : 
            quantity = int(quantity)
            price= float(price)
            if  quantity <= 0 or price<=0:
                print("Lỗi: Số lượng bán phải lớn hơn 0!")
                continue
            if not process_sale(quantity) :
                print(f"Số lượng tồn kho không đủ, tồn kho hiện tại chỉ còn {inventory_stock}") 
                continue
            subtotal, discount, vat, final_total = calculate_bill(quantity, price)

            print("\n-> Hóa đơn chi tiết:")
            print(f"Số lượng: {quantity}")
            print(f"Đơn giá: {price:.2f}")
            print(f"Tạm tính: {subtotal:.2f}")
            print(f"Giảm giá (10%): {discount:.2f}")
            print(f"Thuế VAT (8%): {vat:.2f}")
            print(f"Tổng thanh toán: {final_total:.2f}")
            print("Đã bán thành công")
            total_revenue += final_total
            inventory_stock -= quantity
            break
        except ValueError:
            print("LỖI: Vui lòng nhập một số nguyên hợp lệ!!!")
       
def print_report():
    print("--- BÁO CÁO KINH DOANH --- ")
    print(f"Tổng kho hiện tại : {inventory_stock}")
    print(f"Tổng doanh thu : {total_revenue}")
    
while True:
    choice = input('''
        ========== TECHSTORE MANAGEMENT SYSTEM ==========
        1. Nhập thêm hàng vào kho
        2. Bán hàng (Tính toán hóa đơn)
        3. Xem báo cáo tổng quan
        4. Thoát chương trình
        =================================================
        Chọn chức năng (1-4): ''').strip()
    match choice:
        case '1':
            add_stock()
        case '2':
            sell_products()
        case '3':
            print_report()
        case '4':
            print("THOÁT CHƯƠNG TRÌNH!!!")
            break
        case _:
            print("LỰA CHỌN KHÔNG HỢP LỆ!!!")
                