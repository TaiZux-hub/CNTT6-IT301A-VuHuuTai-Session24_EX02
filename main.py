"""Menu tương tác cho Galaxy Ticket Report CLI."""
from doanh_thu_rap import (
    make_sales,
    check_day,
    build_prefix,
    tickets_between,
    average_between,
    add_day,
    total_tickets,
)


def read_integer(prompt):
    """Đọc số nguyên; trả về None nếu dữ liệu nhập không phải số nguyên."""
    raw = input(prompt).strip()
    try:
        # Không chấp nhận dạng như 3.0 hoặc 2abc.
        return int(raw)
    except ValueError:
        return None


def print_menu():
    print("===== GALAXY CINEMA - SỐ VÉ THEO KHOẢNG NGÀY =====")
    print("1. Xem số vé từng ngày")
    print("2. Tổng vé trong khoảng ngày")
    print("3. Trung bình trong khoảng ngày")
    print("4. Thêm ngày mới")
    print("5. Thoát")


def main():
    sales = make_sales()
    prefix = build_prefix(sales)

    print_menu()
    while True:
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            for day, tickets in enumerate(sales, start=1):
                print(f"Ngày {day}: {tickets} vé")
            print(f"Có {len(sales)} ngày")

        elif choice in ("2", "3"):
            start_day = read_integer("Từ ngày: ")
            end_day = read_integer("Đến ngày: ")

            # Không thể tạo thông báo khoảng hợp lệ nếu người dùng nhập chữ.
            if start_day is None or end_day is None:
                print(f"Lỗi: Ngày phải là số nguyên từ 1 đến {len(sales)}")
            elif not check_day(start_day, len(sales)) or not check_day(end_day, len(sales)):
                print(f"Lỗi: Ngày phải là số nguyên từ 1 đến {len(sales)}")
            elif start_day > end_day:
                print(f"Lỗi: Khoảng ngày không hợp lệ: {start_day} - {end_day}")
            elif choice == "2":
                total = tickets_between(prefix, start_day, end_day)
                print(f"Ngày {start_day} đến {end_day}: {total} vé")
            else:
                average = average_between(prefix, start_day, end_day)
                print(
                    f"Trung bình ngày {start_day} đến {end_day}: "
                    f"{average:.1f} vé/ngày"
                )

        elif choice == "4":
            tickets = read_integer("Số vé ngày mới: ")
            if tickets is None or not 0 <= tickets <= 100000:
                print("Lỗi: Số vé phải là số nguyên từ 0 đến 100000")
            else:
                new_day = add_day(sales, prefix, tickets)
                print(f"Đã thêm ngày {new_day}: {tickets} vé")

        elif choice == "5":
            print(
                f"Tổng {total_tickets(prefix)} vé trong {len(sales)} ngày. "
                "Tạm biệt!"
            )
            break

        else:
            print("Lỗi: Chức năng phải là số nguyên từ 1 đến 5")

        print("\n[menu chính]")


if __name__ == "__main__":
    main()
