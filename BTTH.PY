print("=== HỆ THỐNG ĐÁNH GIÁ SỨC KHỎE BỆNH NHÂN ===")

name = input("Nhập tên bệnh nhân: ")
yob = int(input("Nhập năm sinh: ")) # Year of Birth (Năm sinh)
sick_days = int(input("Nhập số ngày bị bệnh: "))
temperature = float(input("Nhập nhiệt độ cơ thể (°C): "))
base_fee = float(input("Nhập chi phí khám (VNĐ): "))

if name.strip() == "":
    print("LỖI: Tên bệnh nhân không được để trống!")
elif yob < 1900 or yob > 2026:
    print("LỖI: Năm sinh không hợp lệ (Phải từ 1900 đến 2026)!")
elif sick_days < 0:
    print("LỖI: Số ngày bị bệnh không được nhỏ hơn 0!")
elif temperature < 30 or temperature > 45:
    print("LỖI: Nhiệt độ cơ thể phải nằm trong khoảng 30°C đến 45°C!")
elif base_fee <= 0:
    print("LỖI: Chi phí khám phải lớn hơn 0!")

else:
    age = 2026 - yob
    extra_fee = base_fee * 0.10
    total_fee = base_fee + extra_fee

    if temperature > 38 and sick_days > 3:
        health_status = "Nguy hiểm"
    elif temperature > 38:
        health_status = "Sốt cao"
    elif temperature > 37.5:
        health_status = "Sốt nhẹ"
    else:
        health_status = "Bình thường"

    if health_status == "Nguy hiểm":
        if age > 60:
            priority = "Cấp cứu"
        else:
            priority = "Ưu tiên cao"
    else:
        priority = "Bình thường"

    fee_level = "Cao" if total_fee > 500000 else "Thấp"

    print("\n---------------------------------------")
    print("          KẾT QUẢ ĐÁNH GIÁ             ")
    print("---------------------------------------")
    print(f"Bệnh nhân    : {name.strip()}")
    print(f"Tuổi         : {age} tuổi")
    print(f"Tình trạng   : {health_status}")
    print(f"Mức ưu tiên  : {priority}")
    print(f"Tổng chi phí : {total_fee:,} VNĐ (Mức: {fee_level})")
    print("---------------------------------------")
