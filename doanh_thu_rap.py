"""Các hàm nghiệp vụ cho Galaxy Ticket Report CLI.

Mảng cộng dồn dùng chỉ số ngày bắt đầu từ 1:
prefix[0] = 0
prefix[d] = tổng vé từ ngày 1 đến ngày d.
"""


def make_sales():
    """Trả về dữ liệu mẫu 14 ngày của Galaxy Cinema."""
    return [120, 95, 80, 150, 210, 340, 310, 130, 90, 85, 160, 230, 360, 330]


def check_day(day, total_days):
    """Kiểm tra ngày là số nguyên trong đoạn [1, total_days]."""
    return isinstance(day, int) and not isinstance(day, bool) and 1 <= day <= total_days


def build_prefix(sales):
    """Dựng mảng cộng dồn một lần; prefix luôn có thêm ô 0 ở đầu."""
    prefix = [0]
    for tickets in sales:
        prefix.append(prefix[-1] + tickets)
    return prefix


def tickets_between(prefix, start_day, end_day):
    """Tổng vé trong đoạn ngày đóng [start_day, end_day], O(1)."""
    if not (1 <= start_day <= end_day < len(prefix)):
        raise ValueError(
            f"Khoảng ngày không hợp lệ: {start_day} - {end_day}"
        )
    return prefix[end_day] - prefix[start_day - 1]


def average_between(prefix, start_day, end_day):
    """Trung bình vé/ngày trong đoạn đóng, O(1)."""
    total = tickets_between(prefix, start_day, end_day)
    return total / (end_day - start_day + 1)


def add_day(sales, prefix, tickets):
    """Thêm một ngày vào cuối dữ liệu và cập nhật prefix bằng đúng một append."""
    if not isinstance(tickets, int) or isinstance(tickets, bool) or not 0 <= tickets <= 100000:
        raise ValueError("Số vé phải là số nguyên từ 0 đến 100000")
    sales.append(tickets)
    prefix.append(prefix[-1] + tickets)
    return len(sales)


def total_tickets(prefix):
    """Tổng vé của tất cả ngày hiện có."""
    return prefix[-1]
