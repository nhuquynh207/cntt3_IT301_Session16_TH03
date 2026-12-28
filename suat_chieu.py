"""Lịch suất chiếu Galaxy Cinema: xếp theo giờ hoặc theo ghế trống, thêm suất, đặt vé."""


def make_shows():
    """Có sẵn. Dữ liệu mẫu: list các suất [mã suất, tên phim, giờ HH:MM, số ghế trống]."""
    return [["S1", "Mắt Biếc 2", "19:30", 42], ["S2", "Lật Mặt 8", "09:15", 120], ["S3", "Mắt Biếc 2", "14:00", 5],
            ["S4", "Hoạt hình Tí Hon", "10:45", 0], ["S5", "Lật Mặt 8", "21:50", 42]]


def check_time(text):
    """Giờ dạng HH:MM từ 08:00 đến 23:59; trả chuỗi đã bỏ khoảng trắng."""
    text =text.strip()
    if len(text) != 5 or text[2] != ":" or not text[:2].isdigit() or not text[3:].isdigit():
        raise ValueError("Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59")

    if int(text[:2])< 8 or int(text[:2])>23 or int(text[3:]) <0 or int(text[3:]) >59:
        raise ValueError("Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59")
    return text

def find_show(shows, code):
    """Suất có mã code (không phân biệt hoa thường); không có thì ValueError."""
    code = code.strip()
    n = len(shows)
    for i in range(n):
        if shows[i][0].upper() == code.upper():
            return shows[i]
    raise ValueError(f"Không có suất {code}")


def add_show(shows, code, film, time_text, seats_text):
    """Thêm suất; trả mã suất."""
    code = code.strip()
    film = film.strip()
    if code == "":
        raise ValueError("Mã suất trống hoặc đã có: " + code)
    n = len(shows)
    for i in range(n):
        if shows[i][0].upper() == code.upper():
            raise ValueError("Mã suất trống hoặc đã có: " + code)
    if film == "":
        raise ValueError("Tên phim không được để trống")
    time_text = check_time(time_text)
    try:
        seats = int(seats_text)
    except (ValueError, TypeError):
        raise ValueError("Số ghế phải là số nguyên từ 0 đến 200")

    if str(seats) != str(seats_text).strip() or seats < 0 or seats > 200:
        raise ValueError("Số ghế phải là số nguyên từ 0 đến 200")

    shows.append([code, film, time_text, seats])

    return code

def sort_shows(shows, mode):
    """(list MỚI đã xếp, số lượt) bằng Bubble sort có cờ; mode "gio": giờ tăng dần, "ghe": ghế trống giảm dần; cùng khóa theo mã."""
    result = [show.copy() for show in shows]
    n = len(result)
    count = 0
    for i in range(n - 1):
        swapped = False
        for j in range(n - i - 1):
            if mode == "gio":
                if result[j][2] > result[j + 1][2]:
                    temp = result[j]
                    result[j] = result[j + 1]
                    result[j + 1] = temp
                    swapped = True
            elif mode == "ghe":
                if result[j][3] < result[j + 1][3]:
                    temp = result[j]
                    result[j] = result[j + 1]
                    result[j + 1] = temp
                    swapped = True
        count += 1
        if not swapped:
            break
    return result, count
        


def book(shows, code, qty_text):
    """Đặt qty vé (1 đến 10) cho suất code; trả số ghế còn lại."""
    show = find_show(shows, code)
    try:
        qty = int(qty_text)
    except (ValueError, TypeError):
        raise ValueError("Số vé phải từ 1 đến 10")
    if str(qty).strip() != str(qty_text).strip() or qty < 1 or qty > 10:
        raise ValueError("Số vé phải từ 1 đến 10")
    if qty > show[3]:
        raise ValueError(f"Suất {show[0]} chỉ còn {show[3]} ghế")
    show[3] -= qty
    return show[3]
