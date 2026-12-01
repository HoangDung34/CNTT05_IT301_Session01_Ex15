"""Báo cáo khách hàng thân thiết trên Shopee."""

import time


def loyal_customers(buyers, min_orders):
    """Trả về list mã khách có từ min_orders đơn trở lên, xếp tăng dần theo mã (dùng count())."""
    if min_orders <= 0 or not buyers:
        return []

    # Tạo bản sao đã chuẩn hóa để không làm thay đổi list đầu vào
    normalized = [b.strip().upper() for b in buyers]
    result = []

    for code in normalized:
        # Dùng >= thay vì > để lấy cả trường hợp có đúng min_orders đơn
        if normalized.count(code) >= min_orders and code not in result:
            result.append(code)

    result.sort()
    return result


def loyal_customers_fast(buyers, min_orders):
    """Trả về list mã khách có từ min_orders đơn trở lên, xếp tăng dần (O(n log n), không dùng set/dict)."""
    if min_orders <= 0 or not buyers:
        return []

    # Chuẩn hóa và sắp xếp trên list mới, không sửa buyers gốc
    sorted_buyers = sorted(b.strip().upper() for b in buyers)
    result = []

    current = sorted_buyers[0]
    count = 1

    # Duyệt 1 lượt qua dãy đã sắp xếp để đếm số đơn liên tiếp của từng khách
    for code in sorted_buyers[1:]:
        if code == current:
            count += 1
        else:
            if count >= min_orders:
                result.append(current)
            current = code
            count = 1

    if count >= min_orders:
        result.append(current)

    return result


if __name__ == "__main__":
    test_cases = [
        (["KH01", "KH02", "KH01"], 2),
        (["KH03", "KH01", "kh03 ", "KH02", " kh01", "KH03"], 2),
        (["KH09", "KH02", "KH09", "KH02"], 2),
        (["KH01", "KH01", "KH02"], 1),
        (["KH02", "KH01", "kh01 "], 2),
        ([], 1),
    ]

    for idx, (buyers_data, threshold) in enumerate(test_cases, start=1):
        snapshot = list(buyers_data)
        r1 = loyal_customers(buyers_data, threshold)
        r2 = loyal_customers_fast(buyers_data, threshold)
        assert buyers_data == snapshot, f"Bộ {idx} bị sửa list đầu vào!"
        print(f"Bộ {idx}: count() -> {r1} | fast -> {r2}")

    # Đo thời gian với 50.000 đơn của 25.000 khách
    large_buyers = [f"KH{i % 25000:05d}" for i in range(50000)]

    t0 = time.perf_counter()
    res_slow = loyal_customers(large_buyers, 2)
    t1 = time.perf_counter()
    res_fast = loyal_customers_fast(large_buyers, 2)
    t2 = time.perf_counter()

    assert res_slow == res_fast
    print(f"50.000 đơn - loyal_customers (count): {t1 - t0:.4f}s")
    print(f"50.000 đơn - loyal_customers_fast:      {t2 - t1:.4f}s")