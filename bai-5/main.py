"""Chương trình menu dòng lệnh sao kê MB Bank. Chạy: python main.py"""
import sys
from sao_ke import make_txs, money, add_tx, latest_first, capacity_steps, benchmark

SIZES = (20000, 40000, 80000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== MB BANK - SAO KÊ TÀI KHOẢN =====")
    print("1. Xem sao kê gần nhất")
    print("2. Ghi giao dịch")
    print("3. Quan sát dung lượng list")
    print("4. Đo bản cũ và bản mới")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    txs = make_txs()

    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ")
            if choice == "":
                print("Lựa chọn không hợp lệ.")
                continue
            choice = int(choice)
        except ValueError:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
            continue

        match choice:
            case 1:
                try:
                    k = int(input("Số giao dịch: "))
                except ValueError:
                    print("Lỗi: Số giao dịch phải là số nguyên dương")
                    continue
                if k <= 0:
                    print("Lỗi: Số giao dịch phải là số nguyên dương")
                    continue
                for code, content, amount in latest_first(txs, k):
                    print(f"{code} | {content} | {money(amount)}")

            case 2:
                content = input("Nội dung: ")
                amount_text = input("Số tiền (âm là tiền ra): ")
                try:
                    tx = add_tx(txs, content, amount_text)
                    print(f"Đã ghi {tx[0]}: {money(tx[2])}.")
                except ValueError as e:
                    print(f"Lỗi: {e}")

            case 3:
                try:
                    n = int(input("Số phần tử (1-100): "))
                except ValueError:
                    print("Lỗi: Số phần tử phải là số nguyên từ 1 đến 100")
                    continue
                if n < 1 or n > 100:
                    print("Lỗi: Số phần tử phải là số nguyên từ 1 đến 100")
                    continue
                print("số phần tử | getsizeof (byte)")
                for count, size in capacity_steps(n):
                    print(f"{count} | {size}")

            case 4:
                print("n | insert(0) (ms) | đọc từ cuối (ms)")
                for n, t_slow, t_fast in benchmark(SIZES):
                    print(f"{n} | {t_slow:.1f} | {t_fast:.2f}")
            case 5:
                print("Cảm ơn quý khách đã sử dụng MB Bank!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()