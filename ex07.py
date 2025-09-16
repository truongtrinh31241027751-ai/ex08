def bai1():
    try:
        num = int(input("Nhập tử số: "))
        den = int(input("Nhập mẫu số: "))
        result = num / den
        print("Kết quả:", result)
    except ZeroDivisionError:
        print("Lỗi: Không thể chia cho 0!")


def bai2():
    try:
        value = input("Nhập số nguyên: ")
        num = int(value)
        print("Bạn nhập:", num)
    except ValueError:
        print("Lỗi: Không phải số nguyên!")


def bai3():
    try:
        a = input("Nhập số thứ nhất: ")
        b = input("Nhập số thứ hai: ")
        if not (a.replace('.', '', 1).isdigit() and b.replace('.', '', 1).isdigit()):
            raise TypeError("Nhập không phải số!")
        a, b = float(a), float(b)
        print("Tổng =", a + b)
    except TypeError as e:
        print("Lỗi:", e)


def bai4():
    numbers = [10, 20, 30]
    try:
        idx = int(input(f"Nhập chỉ số (0–{len(numbers)-1}): "))
        print("Phần tử =", numbers[idx])
    except IndexError:
        print("Lỗi: Chỉ số nằm ngoài phạm vi!")


def bai5():
    try:
        num = input("Nhập số (Ctrl+C để hủy): ")
        print("Bạn đã nhập:", num)
    except KeyboardInterrupt:
        print("\nBạn đã hủy nhập!")


def bai6():
    try:
        a = int(input("Nhập tử số: "))
        b = int(input("Nhập mẫu số: "))
        result = a / b
        print("Kết quả:", result)
    except ArithmeticError as e:
        print("Lỗi toán học:", e)


def main():
    funcs = {
        "1": bai1,
        "2": bai2,
        "3": bai3,
        "4": bai4,
        "5": bai5,
        "6": bai6
    }

    while True:
        print("\n===== MENU =====")
        for i in funcs:
            print(f"{i}. Bài {i}")
        print("0. Thoát")

        chon = input("Chọn bài: ").strip()
        if chon == "0":
            break
        if chon in funcs:
            funcs[chon]()   
        else:
            print("Lỗi hoặc lựa chọn không hợp lệ.")


if __name__ == "__main__":
    main()
