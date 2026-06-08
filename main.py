available_seats = 50
flight_revenue = 0.0
BASE_PRICE = 2000.0
MAX_CAPACITY = 50


def calculate_ticket_cost(quantity, class_type):
    """
    Calculate total ticket price.

    Args:
        quantity (int): number of tickets
        class_type (int): 1 for Economy, 2 for Business

    Returns:
        float: final total price including service fee
    """
    if class_type == 1:
        price = BASE_PRICE
    elif class_type == 2:
        price = BASE_PRICE * 1.5
    else:
        return -1

    subtotal = quantity * price
    service_fee = subtotal * 0.05
    total = subtotal + service_fee

    print("\n-> Xác nhận đặt chỗ:")
    print(f"Số lượng: {quantity} | Hạng: {'Economy' if class_type == 1 else 'Business'}")
    print(f"Tạm tính: ${subtotal}")
    print(f"Phí dịch vụ (5%): ${service_fee}")
    print(f"Tổng thanh toán: ${total}")

    return total


def process_booking(quantity, class_type, total_price):
    global available_seats, flight_revenue

    if quantity > available_seats:
        print(f"Rất tiếc, chuyến bay chỉ còn {available_seats} chỗ trống.")
        return False

    available_seats -= quantity
    flight_revenue += total_price

    print(f"Đặt vé thành công! Ghế trống còn lại: {available_seats}")
    return True


def refund_ticket(quantity):
    global available_seats, flight_revenue

    if quantity <= 0:
        print("Dữ liệu không hợp lệ.")
        return 0.0

    if available_seats + quantity > MAX_CAPACITY:
        print("Lỗi: Số lượng vé hủy vượt quá số vé đã bán ra.")
        return 0.0

    refund_per_ticket = BASE_PRICE * 0.8
    total_refund = refund_per_ticket * quantity

    available_seats += quantity
    flight_revenue -= total_refund

    print("\n--- HỦY VÉ & HOÀN TIỀN ---")
    print(f"Hủy vé thành công. Hệ thống đã hoàn lại: ${total_refund}")
    print(f"Ghế trống hiện tại: {available_seats}")

    return total_refund


def print_flight_status():
    """
    Print current flight status report.

    Shows total capacity, booked seats, available seats, and revenue.
    """
    booked = MAX_CAPACITY - available_seats

    print("\n--- TÌNH TRẠNG CHUYẾN BAY VN2026 ---")
    print(f"Sức chứa tối đa: {MAX_CAPACITY}")
    print(f"Ghế đã đặt: {booked}")
    print(f"Ghế trống: {available_seats}")
    print(f"Tổng doanh thu hiện tại: ${flight_revenue}")


def main():
    while True:
        print("\n============= SKYBOOKING SYSTEM =============")
        print("Chuyến bay: VN2026 | Khởi hành: Hà Nội")
        print("1. Đặt vé máy bay")
        print("2. Hủy vé & Hoàn tiền")
        print("3. Xem tình trạng chuyến bay")
        print("4. Đóng hệ thống")
        print("=============================================")

        choice = input("Chọn chức năng (1-4): ")

        if choice == "1":
            try:
                print("\n--- ĐẶT VÉ MÁY BAY ---")
                quantity = int(input("Nhập số lượng vé: "))
                class_type = int(input("Chọn hạng vé (1: Economy, 2: Business): "))

                if quantity <= 0:
                    print("Dữ liệu rác.")
                    continue

                if class_type not in [1, 2]:
                    print("Dữ liệu rác.")
                    continue

                total_price = calculate_ticket_cost(quantity, class_type)

                if total_price == -1:
                    print("Dữ liệu rác.")
                    continue

                process_booking(quantity, class_type, total_price)

            except ValueError:
                print("Dữ liệu rác.")

        elif choice == "2":
            try:
                print("\n--- HỦY VÉ & HOÀN TIỀN ---")
                quantity = int(input("Nhập số lượng vé muốn hủy: "))
                refund_ticket(quantity)
            except ValueError:
                print("Dữ liệu rác.")

        elif choice == "3":
            print_flight_status()

        elif choice == "4":
            print("Đóng hệ thống. Cảm ơn quý khách!")
            break

        else:
            print("Lựa chọn không hợp lệ!")


main()