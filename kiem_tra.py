"""Kiểm tra 4 nhóm yêu cầu của Galaxy Ticket Report CLI."""
import subprocess
import sys

from doanh_thu_rap import (
    make_sales,
    build_prefix,
    tickets_between,
    average_between,
    add_day,
)


def test_prefix_and_ranges():
    sales = make_sales()
    prefix = build_prefix(sales)
    assert len(sales) == 14
    assert len(prefix) == 15
    assert prefix[0] == 0
    assert tickets_between(prefix, 5, 7) == 860
    assert tickets_between(prefix, 7, 7) == 310
    assert average_between(prefix, 5, 7) == 860 / 3
    print("Mục 1/4: Dữ liệu mẫu, prefix và khoảng ngày — ĐẠT")


def test_edge_cases_and_add():
    sales = make_sales()
    prefix = build_prefix(sales)

    try:
        tickets_between(prefix, 8, 7)
        raise AssertionError("Phải từ chối khoảng ngược")
    except ValueError:
        pass

    old_length = len(sales)
    try:
        add_day(sales, prefix, 100001)
        raise AssertionError("Phải từ chối số vé ngoài giới hạn")
    except ValueError:
        pass
    assert len(sales) == old_length
    assert len(prefix) == old_length + 1

    new_day = add_day(sales, prefix, 0)
    assert new_day == 15
    assert tickets_between(prefix, 14, 15) == 330
    print("Mục 2/4: Khoảng ngược, số vé sai, thêm ngày và vé 0 — ĐẠT")


def test_large_data_constant_query():
    # Kiểm tra quy mô lớn; tickets_between chỉ dùng hai lần truy cập và một phép trừ.
    sales = [1] * 300_000
    prefix = build_prefix(sales)
    assert tickets_between(prefix, 1, 300_000) == 300_000
    assert tickets_between(prefix, 150_000, 150_000) == 1
    print("Mục 3/4: 300.000 ngày, truy vấn O(1) — ĐẠT")


def test_cli():
    # Gồm truy vấn đúng, ngày ngoài miền, khoảng ngược, số vé sai,
    # thêm ngày 0 vé, truy vấn ngày mới, menu sai và thoát.
    user_input = "\n".join([
        "2", "5", "7",
        "2", "0", "7",
        "2", "8", "7",
        "4", "100001",
        "4", "0",
        "2", "14", "15",
        "x",
        "5",
        "",
    ])
    result = subprocess.run(
        [sys.executable, "main.py"],
        input=user_input,
        text=True,
        capture_output=True,
        timeout=10,
        check=True,
    )
    output = result.stdout
    expected = [
        "Ngày 5 đến 7: 860 vé",
        "Lỗi: Ngày phải là số nguyên từ 1 đến 14",
        "Lỗi: Khoảng ngày không hợp lệ: 8 - 7",
        "Lỗi: Số vé phải là số nguyên từ 0 đến 100000",
        "Đã thêm ngày 15: 0 vé",
        "Ngày 14 đến 15: 330 vé",
        "Tổng 2690 vé trong 15 ngày. Tạm biệt!",
    ]
    for message in expected:
        assert message in output, f"Thiếu thông báo: {message!r}\n{output}"
    print("Mục 4/4: Chạy main.py và kiểm tra thông báo CLI — ĐẠT")


if __name__ == "__main__":
    test_prefix_and_ranges()
    test_edge_cases_and_add()
    test_large_data_constant_query()
    test_cli()
    print("\nTẤT CẢ 4 MỤC KIỂM TRA ĐỀU ĐẠT.")
