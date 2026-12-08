from ghe_cgv import make_sample_hall, render, book, cancel, free_count, find_block


def show_menu():
    print()
    print("===== CGV VINCOM BÀ TRIỆU - PHÒNG 3 =====")
    print("1. Xem sơ đồ ghế")
    print("2. Đặt ghế")
    print("3. Hủy ghế")
    print("4. Tìm ghế ngồi cùng nhau")
    print("5. Thoát")


def main():
    hall = make_sample_hall()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            print(render(hall))
            free_seats, total_seats = free_count(hall)
            print(f"Còn trống {free_seats}/{total_seats} ghế")

        elif choice == "2":
            seat_input = input("Ghế (ví dụ C5): ")
            try:
                seat_name = book(hall, seat_input)
                print(f"Đã đặt ghế {seat_name}.")
            except ValueError as err:
                print(f"Lỗi: {err}")

        elif choice == "3":
            seat_input = input("Ghế (ví dụ C5): ")
            try:
                seat_name = cancel(hall, seat_input)
                print(f"Đã hủy ghế {seat_name}.")
            except ValueError as err:
                print(f"Lỗi: {err}")

        elif choice == "4":
            raw_people = input("Số người: ").strip()
            try:
                num_people = int(raw_people)
            except ValueError:
                print("Lỗi: Số người phải là số nguyên từ 1 đến 10")
                continue

            if num_people < 1 or num_people > 10:
                print("Lỗi: Số người phải là số nguyên từ 1 đến 10")
                continue

            block = find_block(hall, num_people)
            if block is None:
                print("Không còn đủ ghế liền nhau.")
            else:
                start_seat, end_seat = block
                print(f"Gợi ý: {start_seat} đến {end_seat}")

        elif choice == "5":
            print("Chúc quý khách xem phim vui vẻ!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
