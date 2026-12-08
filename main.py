"""Chương trình menu dòng lệnh lộ trình tài xế Ahamove. Chạy: python main.py"""
from lo_trinh import make_route, insert_stop, remove_stop, reverse_route, rotate_route


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== AHAMOVE - LỘ TRÌNH HÔM NAY =====")
    print("1. Xem lộ trình")
    print("2. Chèn điểm dừng")
    print("3. Xóa điểm dừng")
    print("4. Sắp lại lộ trình")
    print("5. Thoát")


def read_pos(prompt):
    """Đọc vị trí là số nguyên; không phải số nguyên báo ValueError("Vị trí phải là số nguyên")."""
    try:
        return int(input(prompt))
    except ValueError:
        raise ValueError("Vị trí phải là số nguyên") from None


def show_route(route):
    """In các điểm dừng theo thứ tự hiện tại."""
    if not route:
        print("Lộ trình rỗng.")
        return
    print(" -> ".join(f"{pos}. {name}" for pos, name in enumerate(route, start=1)))


def rearrange_route(route):
    """Đọc lựa chọn menu phụ và in số lần đổi chỗ."""
    print("1. Đảo ngược lộ trình")
    print("2. Bắt đầu từ điểm thứ k")
    choice = input("Chọn chức năng (1-2): ").strip()
    if choice == "1":
        swaps = reverse_route(route)
        print(f"Đã đảo ngược ({swaps} lần đổi chỗ).")
    elif choice == "2":
        start_pos = read_pos("Bắt đầu từ điểm thứ: ")
        swaps = rotate_route(route, start_pos)
        print(f"Đã xoay ({swaps} lần đổi chỗ).")
    else:
        print("Lựa chọn không hợp lệ.")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    route = make_route()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
            if choice == "1":
                show_route(route)
            elif choice == "2":
                pos = read_pos("Vị trí chèn: ")
                name = input("Tên điểm dừng: ")
                shifts = insert_stop(route, pos, name)
                print(f"Đã chèn vào vị trí {pos} (dịch {shifts} điểm).")
            elif choice == "3":
                pos = read_pos("Vị trí xóa: ")
                name, shifts = remove_stop(route, pos)
                print(f"Đã xóa {name} (dịch {shifts} điểm).")
            elif choice == "4":
                rearrange_route(route)
            elif choice == "5":
                print("Chúc tài xế giao hàng thuận lợi!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError as error:
            print(f"Lỗi: {error}")
        except EOFError:
            break


if __name__ == "__main__":
    main()
