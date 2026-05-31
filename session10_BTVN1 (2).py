cart_items = [
         ["P001", "Dien thoai iPhone 15", 1, 25000000],
         ["P002", "Op lung Silicon", 2, 150000]
]
while True:
    print(f"Shopee Crat Management System")
    print(f"1. Xem chi tiết giỏ hàng & Tính tổng tiền")
    print(f"2. Thêm sản phẩm mới / Cộng dồn số lượng")
    print(f"3. Cập nhật số lượng của một sản phẩm")
    print(f"4. Xóa sản phẩm khỏi giỏ hàng")
    print(f"5. Thoát chương trình")
    choose = int(input("Nhập lựa chọn chức năng (1-5): "))
    match choose:
        case 1:
            print(f"{'STT':<5} | {'MÃ SP':<10} | {'Tên Sản Phẩm':<25} | {'SL':<5} | {'Đơn Giá':<10} | {'Thành Tiền'}")

            for i in range (len(cart_items)):
                id, name, amount, price = cart_items[i]
                total = price * amount
                print(f"{i + 1:<5} | {id:<10} | {name:<25} | {amount:<5} | {price:<10} | {total}")
        case 2:
            new_id = str(input("Nhập mã sản phẩm: "))
            new_amount = int(input("Nhập số lượng: "))
            found = False
            for i in cart_items :
                if i[0] == new_id:
                    i[2] += new_amount
                    found = True
                    print("Đã cập nhật số lượng thành công")
                    break
            if not found:
                new_product = input("Nhập tên sản phẩm: ")
                new_price = int(input("Nhập đơn giá: "))
                cart_items.append([new_id, new_product, new_amount, new_price])
                print("Thêm sản phẩm thành công")
        case 3:
            search_id = input("Nhập mã sản phẩm: " )
            for idx,i in enumerate(cart_items):
                if i[0] == search_id:
                    new_amount = int(input("Nhập số lượng cần thay đổi : "))
                    if new_amount < 0 :
                        print("Lỗi nhập liệu, hủy thao tác")
                        found = True
                        break
                    cart_items[idx][2] = new_amount
                    print("Cập nhật thành công")
                    found = True
                    break
            if not found:
                print("không tìm thấy sản phẩm")
        case 4:
            search_id = input("Nhập mã sản phẩm: ")
            found = False
            for idx,i in enumerate(cart_items):
                if i[0] == search_id:
                    cart_items.pop(idx)
                    print("Đã xóa thành công")
                    found = True
                    break
            if not found:
                print("Không tìm thấy")
        case 5:
            print("Đang thoát")
            break
        case _:
            print("Chọn không hợp lệ ( 1-4)")