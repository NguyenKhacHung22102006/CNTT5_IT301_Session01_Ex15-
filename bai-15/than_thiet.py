"""Báo cáo khách hàng thân thiết của gian hàng Shopee. Hàm loyal_customers do trợ lý AI viết."""


def loyal_customers(buyers, min_orders):
    """Trả về list mã khách có từ min_orders đơn trở lên, xếp tăng dần theo mã."""
    normalized = []
    for buyer in buyers:
        if isinstance(buyer, str):
            normalized.append(buyer.strip().upper())

    result = []
    for b in normalized:
        if normalized.count(b) >= min_orders and b not in result:
            result.append(b)
    return sorted(result)


def loyal_customers_fast(buyers, min_orders):
    """Giải pháp thứ hai do bạn đề xuất: cùng kết quả với loyal_customers nhưng nhanh hơn khi danh sách dài."""
    normalized = []
    for buyer in buyers:
        if isinstance(buyer, str):
            normalized.append(buyer.strip().upper())

    normalized.sort()
    result = []
    i = 0
    while i < len(normalized):
        code = normalized[i]
        j = i + 1
        while j < len(normalized) and normalized[j] == code:
            j += 1
        if j - i >= min_orders:
            result.append(code)
        i = j
    return result


if __name__ == "__main__":
    cases = [
        (["KH01", "KH02", "KH01"], 2),
        (["kh03 ", "KH03", "KH03"], 2),
        (["KH09", "KH02", "KH09", "KH02"], 2),
        (["KH01", "KH02"], 2),
        ([], 2),
        (["KH01"] * 50000, 50000),
    ]
    for index, (buyers, min_orders) in enumerate(cases, start=1):
        print(index, loyal_customers(buyers, min_orders), loyal_customers_fast(buyers, min_orders))
