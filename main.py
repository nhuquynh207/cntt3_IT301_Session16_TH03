"""Chương trình menu dòng lệnh lịch suất chiếu Galaxy Cinema. Chạy: python main.py"""
from suat_chieu import make_shows, add_show, sort_shows, book


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== GALAXY CINEMA - LỊCH SUẤT CHIẾU =====")
    print("1. Xem suất chiếu")
    print("2. Thêm suất chiếu")
    print("3. Đặt vé")
    print("4. Thoát")


def main():
    """Vòng lặp menu; chức năng 1 có menu phụ (1. Theo giờ chiếu, 2. Theo ghế trống); lỗi in "Lỗi: <thông báo>"."""
    shows = make_shows()
    while True:
        show_menu()
        choice = input("Chọn chức năng: ")
        match choice:
            case "1":
                print("1. Theo giờ chiếu")
                print("2. Theo ghế trống")
                mode = input("Chọn cách sắp xếp: ")
                if mode == "1":
                    result, count = sort_shows(shows, "gio")
                elif mode == "2":
                    result, count = sort_shows(shows, "ghe")
                else:
                    print("Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.")
                    continue
                for show in result:
                    status = show[3]
                    if status == 0:
                        status = "Hết vé"
                    print(show[0], show[1], show[2], status)
                print(f"(xếp xong sau {count} lượt)")
            case "2":
                code = input("Nhập mã suất: ")
                film = input("Nhập tên phim: ")
                time_text = input("Nhập giờ chiếu: ")
                seats_text = input("Nhập số ghế: ")
                try:
                    add_show(shows, code, film, time_text, seats_text)
                    print("Thêm suất chiếu thành công")
                except ValueError as e:
                    print("Lỗi:", e)
            case "3":
                code = input("Nhập mã suất: ")
                qty_text = input("Nhập số vé: ")
                try:
                    remaining = book(shows, code, qty_text)
                    print("Đặt vé thành công")
                    print("Số ghế còn lại:", remaining)
                except ValueError as e:
                    print("Lỗi:", e)
            case "4":
                print("Thoát chương trình")
                break
            case _:
                print("Lựa chọn không hợp lệ")



if __name__ == "__main__":
    main()
