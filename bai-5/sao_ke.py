"""Nghiệp vụ sao kê tài khoản trên ứng dụng MB Bank.

Lịch sử giao dịch là list, cũ trước mới sau; mỗi giao dịch là [mã, nội dung, số tiền] (số tiền âm là tiền ra).
Sao kê hiển thị mới nhất trước.
"""
import sys
import timeit

SAMPLE = [
    ["MB001", "Lương tháng 10", 15000000], ["MB002", "Tiền điện", -650000], ["MB003", "Chuyển khoản cho mẹ", -2000000],
    ["MB004", "Hoàn tiền Shopee", 120000], ["MB005", "Tiền nhà", -4500000],
]


def make_txs():
    """Có sẵn. Trả về bản sao lịch sử mẫu."""
    return [t[:] for t in SAMPLE]


def make_big_txs(n):
    """Có sẵn. Lịch sử giả lập n giao dịch."""
    return [[f"MB{k + 1:06d}", "Giao dịch", (k % 7 - 3) * 10000] for k in range(n)]


def money(amount):
    """Có sẵn. -650000 -> "-650.000đ", 120000 -> "+120.000đ"."""
    return ("+" if amount > 0 else "-") + f"{abs(amount):,}".replace(",", ".") + "đ"


def statement_slow(txs):
    """Có sẵn. Bản cũ: list mọi giao dịch, mới nhất trước, dựng bằng insert(0, ...)."""
    result = []
    for tx in txs:
        result.insert(0, tx)
    return result


def add_tx(txs, content, amount_text):
    """Ghi giao dịch vào cuối, mã "MB" + số thứ tự 3 chữ số (ít nhất). Lỗi (lịch sử giữ nguyên):
    "Nội dung không được để trống", "Số tiền phải là số nguyên khác 0 (âm là tiền ra)"."""
    content = content.strip()
    if not content:
        raise ValueError("Nội dung không được để trống")
    
    try:
        if amount_text == "":
            raise ValueError
        amount = int(amount_text)
    except ValueError:
        raise ValueError("Số tiền phải là số nguyên khác 0 (âm là tiền ra)")
    if amount == 0: 
        raise ValueError("Số tiền phải là số nguyên khác 0 (âm là tiền ra)")
    
    # Đang có len(txs) giao dịch thì giao dịch tiếp theo có số thứ tự là len(txs) + 1.
    # :03d nghĩa là in số nguyên (d) tối thiểu 3 chữ số, thiếu thì tự bù 0 ở đầu (6 -> 006, 100 -> 100, 1000 -> 1000)
    code = f"MB{len(txs) + 1:03d}"
    tx = [code, content, amount]
    txs.append(tx)
    return tx


def latest_first(txs, k):
    """List k giao dịch gần nhất, mới nhất trước (k lớn hơn số giao dịch thì trả tất cả). Đọc theo chỉ số từ cuối, dùng append;
    không dùng insert, reverse, [::-1], reversed. Không làm đổi txs."""
    if k <= 0 or not txs:
        return []
    n = len(txs)
    # Chỉ số đánh từ 0..n-1 nên phần tử mới nhất luôn nằm ở n - 1
    start = n - 1
    # Muốn lấy k phần tử cuối thì phần tử cũ nhất cần lấy ở vị trí n - k
    # Vì range(..., stop, -1) dừng trc stop (không lấy stop), nên phải trừ thêm 1 thành n - k - 1
    stop = max(-1, n - k - 1)    # Dùng max để nếu k > n, vd n=5, k=10 thì n-k-1=-6 phải chặn stop ở -1 để dừng đúng tại chỉ số 0, tránh đọc lố sang chỉ số âm
    result = []
    for i in range(start, stop, -1):  # Bước -1 để giảm dần chỉ số từ cuối về đầu, vd n=5, k=3, range(4, 1, -1) sẽ chạy là i = 4, 3, 2
        result.append(txs[i])
    return result


def capacity_steps(n):
    """Thêm lần lượt n phần tử (số 0) vào một list rỗng; trả về list bộ (số phần tử, sys.getsizeof) tại lúc bắt đầu
    và mỗi khi getsizeof thay đổi (tức là list vừa chuyển sang vùng nhớ lớn hơn)."""
    lst = []
    last_size = sys.getsizeof(lst)
    # sys.getsizeof(lst) đo tổng byte mà bản thân vỏ list + mảng con trỏ đang chiếm
    steps = [(0, last_size)]
    for i in range(1, n + 1):
        lst.append(0)
        # Python cấp phát dư chỗ trống sẵn, nên đa số lần append thì size không đổi
        size = sys.getsizeof(lst)
        # Chỉ khi chỗ trống đầy, Python mới xin vùng nhớ mới lớn hơn làm size nhảy vọt, ghi nhận mốc thay đổi này
        if size != last_size:
            steps.append((i, size))
            last_size = size   # cập nhật mốc mới để vòng sau tiếp tục phát hiện lần tăng tiếp theo
    return steps
# print(capacity_steps(7))

def benchmark(sizes, number=3):
    """Với từng n trong sizes, trên make_big_txs(n): đo bằng timeit một lần statement_slow và một lần latest_first(txs, n) (ms).
    Trả về list bộ (n, ms bản cũ, ms bản mới)."""
    results = []
    for n in sizes:
        txs = make_big_txs(n)
        t_slow = timeit.timeit(lambda: statement_slow(txs), number=number) * 1000 / number  # timeit cần nhận một hàm không tham số nên bọc lời gọi vào lambda: ... để nó tự chạy đủ number lần
        t_fast = timeit.timeit(lambda: latest_first(txs, n), number=number) * 1000 / number # timeit trả về tổng thời gian tính bằng s, nhân 1000 ra mili-giây rồi / number để lấy trung bình 1 lần
        results.append((n, t_slow, t_fast))
    return results