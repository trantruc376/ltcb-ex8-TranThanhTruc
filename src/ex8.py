#Write a Python program:
#1.to handle a ZeroDivisionError exception when dividing a number by zero.
try:
    a = float(input("Nhập tử số: "))
    b = float(input("Nhập mẫu số: "))
    print("Kết quả =", a / b)
except ZeroDivisionError:
    print("Lỗi: Không thể chia cho 0!")

#2.that prompts the user to input an integer and raises a ValueError exception if the input is not a valid integer.
try:
    s = input("Nhập một số nguyên: ")
    if not s.lstrip("+-").isdigit():
        raise ValueError("Không phải số nguyên hợp lệ.")
    n = int(s)
    print("Bạn đã nhập:", n)
except ValueError as e:
    print("Lỗi:", e)

#3.that prompts the user to input two numbers and raises a TypeError exception if the inputs are not numerical.
try:
    x_raw = input("Nhập số thứ nhất: ")
    y_raw = input("Nhập số thứ hai: ")
    try:
        x = float(x_raw)
        y = float(y_raw)
    except ValueError as err:
        raise TypeError("Hai giá trị phải là số.") from err

    print("Tổng =", x + y)
except TypeError as e:
    print("Lỗi:", e)

#4.that executes an operation on a list and handles an IndexError exception if the index is out of range.
data = [10, 20, 30]
try:
    i = int(input("Nhập vị trí cần truy cập (0..2): "))
    print("Giá trị tại vị trí", i, "là", data[i])
except IndexError:
    print("Lỗi: Chỉ số nằm ngoài phạm vi danh sách.")
except ValueError:
    print("Lỗi: Chỉ số phải là số nguyên.")

# 5) KeyboardInterrupt khi người dùng hủy nhập
try:
    s = input("Nhập một số (nhấn Ctrl+C để hủy): ")
    num = float(s)
    print("Bạn nhập:", num)
except KeyboardInterrupt:
    print("\nBị hủy bởi người dùng (KeyboardInterrupt).")

#6.that executes division and handles an ArithmeticError exception if there is an arithmetic error.
try:
    a = float(input("Nhập a: "))
    b = float(input("Nhập b: "))
    print("a / b =", a / b)
except ArithmeticError as e:
    print("Lỗi số học:", e)
except ValueError:
    print("Lỗi: Phải nhập số.")


