import sys

def input_non_empty_string(prompt: str) -> str:
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("[Lỗi]: Thông tin nhập vào không được để trống! Vui lòng nhập lại.")


def input_positive_integer(prompt: str) -> int:
    while True:
        try:
            value = int(input(prompt))
            if value > 0:
                return value
            else:
                print("[Lỗi]: Giá trị phải là số nguyên lớn hơn 0! Vui lòng nhập lại.")
        except ValueError:
            print("[Lỗi]: Định dạng không hợp lệ! Vui lòng nhập một số nguyên.")


def display_orders(order_list: list) -> None:
    if not order_list:
        print("Hệ thống hiện chưa có đơn hàng nào!")
        return

    print("— DANH SÁCH ĐƠN HÀNG ĐẠI LÝ —")
    header = f"{'MÃ ĐƠN':<8} | {'TÊN ĐẠI LÝ':<22} | {'GIÁ TRỊ (VND)':<15} | {'TRẠNG THÁI':<10}"
    print(header)
    print("-" * len(header))

    for order in order_list:
        print(f"{order['id']:<8} | {order['name']:<22} | {order['price']:<15} | {order['status']:<10}")


def add_new_order(order_list: list) -> None:
    print("— TẠO MỚI ĐƠN HÀNG —")
    order_id = input_non_empty_string("Nhập mã đơn hàng: ").upper()

    for order in order_list:
        if order['id'] == order_id:
            print(f"[Lỗi]: Mã đơn hàng này đã tồn tại trong hệ thống! (ERR-01)")
            return

    order_name = input_non_empty_string("Nhập tên đại lý: ")
    order_price = input_positive_integer("Nhập giá trị đơn hàng (VND): ")

    new_order = {
        'id': order_id,
        'name': order_name,
        'price': order_price,
        'status': 'Unpaid'
    }
    order_list.append(new_order)
    print(f"[Thành công]: Đơn hàng {order_id} đã được tạo thành công!")


def update_payment_status(order_list: list) -> None:
    print("— CẬP NHẬT TRẠNG THÁI THANH TOÁN —")
    order_id = input_non_empty_string("Nhập mã đơn hàng cần cập nhật: ").upper()

    for order in order_list:
        if order['id'] == order_id:
            if order['status'] == 'Paid':
                print(f"[Lỗi]: Đơn hàng này đã được thanh toán trước đó! (ERR-04)")
                return
            else:
                order['status'] = 'Paid'
                print(f"Tìm thấy đơn hàng của: {order['name']} (Giá trị: {order['price']})")
                print(f"[Thành công]: Đơn hàng {order_id} đã được cập nhật trạng thái ĐÃ THANH TOÁN!")
                return

    print(f"[Lỗi]: Không tìm thấy đơn hàng nào có mã [{order_id}]! (ERR-03)")


def calculate_revenue_and_discount(order_list: list) -> tuple:
    total_revenue = sum(order['price'] for order in order_list if order['status'] == 'Paid')

    if total_revenue >= 100000000:
        discount_percentage = 5
    else:
        discount_percentage = 0

    discount_amount = int(total_revenue * (discount_percentage / 100))
    
    return total_revenue, discount_percentage, discount_amount


def main():
    orders = [
        {'id': 'HD01', 'name': 'Dai ly Hoang Long', 'price': 45000000, 'status': 'Paid'},
        {'id': 'HD02', 'name': 'Tap hoa Minh Thu', 'price': 15000000, 'status': 'Unpaid'}
    ]

    while True:
        print("\n=== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG ĐẠI LÝ ===")
        print("1. Xem danh sách đơn hàng")
        print("2. Tạo mới đơn hàng đại lý")
        print("3. Cập nhật trạng thái thanh toán")
        print("4. Tính tổng doanh thu & Chiết khấu")
        print("5. Thoát chương trình")
        
        try:
            choice = int(input("Mời chọn chức năng (1-5): "))
        except ValueError:
            print("[Lỗi]: Lựa chọn không hợp lệ! Vui lòng nhập số từ 1 đến 5.")
            continue

        print("-" * 40)

        if choice == 1:
            display_orders(orders)
        elif choice == 2:
            add_new_order(orders)
        elif choice == 3:
            update_payment_status(orders)
        elif choice == 4:
            print("— BÁO CÁO TÀI CHÍNH DOANH NGHIỆP —")
            rev, pct, amt = calculate_revenue_and_discount(orders)
            print(f"+ Tổng doanh thu thực tế (Đã thanh toán): {rev:,} VND")
            print(f"+ Tỷ lệ chiết khấu áp dụng: {pct}%")
            print(f"+ Số tiền chiết khấu đại lý nhận lại: {amt:,} VND")
        elif choice == 5:
            print("Cảm ơn bạn đã sử dụng phần mềm!")
            print("[Chương trình kết thúc]")
            sys.exit()
        else:
            print("[Lỗi]: Chức năng không tồn tại! Vui lòng chọn lại từ 1 đến 5.")


if __name__ == "__main__":
    main()