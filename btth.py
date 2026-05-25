import random

print("=========================================")
print("   HỆ THỐNG TIẾP NHẬN BỆNH NHÂN CƠ BẢN   ")
print("=========================================\n")

name = input("1. Nhập tên bệnh nhân: ")
gender = input("2. Nhập giới tính: ")
year_of_birth_str = input("3. Nhập năm sinh: ")
phone = input("4. Nhập số điện thoại: ")
email = input("5. Nhập email: ")
symptom = input("6. Nhập triệu chứng ban đầu: ")
cost_str = input("7. Nhập chi phí khám (VNĐ): ")

year_of_birth = int(year_of_birth_str)
cost = float(cost_str)

random_digits = random.randint(100, 999)
patient_id = f"BN{year_of_birth}{random_digits}"


print("\n" + "="*20 + " THẺ BỆNH NHÂN " + "="*20)
print(f"[-] Mã bệnh nhân   : {patient_id}")
print(f"1. Tên bệnh nhân   : {name:<20} | Kiểu dữ liệu: {type(name)}")
print(f"2. Giới tính       : {gender:<20} | Kiểu dữ liệu: {type(gender)}")
print(f"3. Năm sinh        : {year_of_birth:<20} | Kiểu dữ liệu: {type(year_of_birth)}")
print(f"4. Số điện thoại   : {phone:<20} | Kiểu dữ liệu: {type(phone)}")
print(f"5. Email           : {email:<20} | Kiểu dữ liệu: {type(email)}")
print(f"6. Triệu chứng     : {symptom:<20} | Kiểu dữ liệu: {type(symptom)}")
print(f"7. Chi phí khám    : {cost:<20,.1f} | Kiểu dữ liệu: {type(cost)}")
print("="*55)