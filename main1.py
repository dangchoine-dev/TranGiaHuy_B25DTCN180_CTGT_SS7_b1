from bai1 import make_shelf, normalize_code, import_drug, sell_drug


def print_menu():
    print("===== NHÀ THUỐC LONG CHÂU - QUẦY THUỐC =====")
    print("1. Xem quầy thuốc")
    print("2. Nhập thuốc")
    print("3. Tra cứu thuốc")
    print("4. Bán thuốc")
    print("5. Thoát")


def main():
    shelf = make_shelf()

    while True:
        print_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            drugs = shelf.items()
            if len(drugs) == 0:
                print("Quầy thuốc đang trống.")
            else:
                i = 1
                for d in drugs:
                    print(f"{i}. {d[0]} | {d[1]} | {d[2]} hộp")
                    i += 1
            print(f"Đang lưu {shelf.size()}/{shelf.capacity()} ô, đã chép {shelf.copies} lần")

        elif choice == "2":
            code_text = input("Mã thuốc: ")
            name_text = input("Tên thuốc: ")
            boxes_text = input("Số hộp: ")
            try:
                is_new, code, total_boxes = import_drug(shelf, code_text, name_text, boxes_text)
                if is_new:
                    print(f"Đã thêm mới {code}: còn {total_boxes} hộp.")
                else:
                    print(f"Đã cộng thêm {code}: còn {total_boxes} hộp.")
            except ValueError as e:
                print(f"Lỗi: {e}")

        elif choice == "3":
            code_text = input("Mã thuốc: ")
            try:
                code = normalize_code(code_text)
                before_checks = shelf.checks
                idx = shelf.find(code)
                used_checks = shelf.checks - before_checks
                if idx != -1:
                    drug = shelf.get(idx)
                    print(f"Vị trí {idx + 1}: {drug[1]}, còn {drug[2]} hộp (so sánh {used_checks} mã).")
                else:
                    print(f"Không có thuốc này (so sánh {used_checks} mã).")
            except ValueError as e:
                print(f"Lỗi: {e}")

        elif choice == "4":
            code_text = input("Mã thuốc: ")
            boxes_text = input("Số hộp bán: ")
            try:
                code, left_boxes = sell_drug(shelf, code_text, boxes_text)
                print(f"Đã bán {code}: còn {left_boxes} hộp.")
            except ValueError as e:
                print(f"Lỗi: {e}")

        elif choice == "5":
            print("Cảm ơn đã sử dụng phần mềm. Hẹn gặp lại!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")

        print()


if __name__ == "__main__":
    main()