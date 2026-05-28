quantity = int(input("Mời nhập số lượng nhân viên: "))
for i in range(1,quantity + 1):
    name = input("Mời nhập tên nhân viên: ")
    working_days = int(input("Nhập số ngày làm: "))
    print(f"{name}: "+"*"*working_days)
    if working_days >= 18:
        print("Làm việc chăm chỉ")
    elif working_days < 10 and working_days > 0:
        print("làm việc ít")
    elif working_days == 0:
        print("Nhân viên nghỉ toàn bộ tháng")
    else :
        print("làm việc bình thường")