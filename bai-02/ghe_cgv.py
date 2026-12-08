BOOKED = ["A3", "A4", "C5", "C6", "C7", "E1"]


def make_hall(rows, cols):
    if type(rows) is not int or type(cols) is not int:
        raise ValueError("Kích thước phòng không hợp lệ")
    if rows < 1 or rows > 26 or cols < 1 or cols > 30:
        raise ValueError("Kích thước phòng không hợp lệ")

    hall = []
    for _ in range(rows):
        hall.append(["."] * cols)
    return hall


def make_sample_hall():
    hall = make_hall(5, 10)
    for seat in BOOKED:
        book(hall, seat)
    return hall


def render(hall):
    lines = [f"{chr(65 + r)}  " + " ".join(row) for r, row in enumerate(hall)]
    return "\n".join(lines + ["   " + "MÀN HÌNH".center(2 * len(hall[0]) - 1, "=")])


def parse_seat(hall, text):
    if not isinstance(text, str):
        raise ValueError("Ghế không hợp lệ")

    cleaned = text.strip().upper()
    if len(cleaned) < 2:
        raise ValueError("Ghế không hợp lệ")

    row_char = cleaned[0]
    seat_part = cleaned[1:]
    if not ("A" <= row_char <= "Z") or not seat_part.isascii() or not seat_part.isdigit():
        raise ValueError("Ghế không hợp lệ")

    row_index = ord(row_char) - ord("A")
    col_index = int(seat_part) - 1

    if row_index < 0 or row_index >= len(hall) or col_index < 0 or col_index >= len(hall[0]):
        raise ValueError("Ghế ngoài phòng chiếu")

    return (row_index, col_index)


def book(hall, text):
    row_index, col_index = parse_seat(hall, text)
    seat_name = f"{chr(65 + row_index)}{col_index + 1}"
    if hall[row_index][col_index] == "X":
        raise ValueError(f"Ghế {seat_name} đã có người đặt")
    hall[row_index][col_index] = "X"
    return seat_name


def cancel(hall, text):
    row_index, col_index = parse_seat(hall, text)
    seat_name = f"{chr(65 + row_index)}{col_index + 1}"
    if hall[row_index][col_index] == ".":
        raise ValueError(f"Ghế {seat_name} chưa được đặt")
    hall[row_index][col_index] = "."
    return seat_name


def free_count(hall):
    free_seats = 0
    total_seats = 0
    for row in hall:
        for seat in row:
            total_seats += 1
            if seat == ".":
                free_seats += 1
    return (free_seats, total_seats)


def find_block(hall, k):
    if k < 1 or k > len(hall[0]):
        return None

    for row_index, row in enumerate(hall):
        streak = 0
        for col_index, seat in enumerate(row):
            if seat == ".":
                streak += 1
                if streak == k:
                    row_letter = chr(65 + row_index)
                    start_col = col_index - k + 1
                    return (f"{row_letter}{start_col + 1}", f"{row_letter}{col_index + 1}")
            else:
                streak = 0
    return None
