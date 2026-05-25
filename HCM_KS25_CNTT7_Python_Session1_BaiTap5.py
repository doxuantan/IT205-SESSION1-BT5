
print("==========================================")
print("      KIOSK TIEP NHAN BENH NHAN")
print("        BENH VIEN SUC KHOE VANG")
print("==========================================")
print("Vui long nhap thong tin theo huong dan.")
print()

patient_id = input("Nhap ma benh nhan.\n" "Vi du: BN001\n" ">> ")
patient_name = input( "\nNhap ho va ten benh nhan.\n" "Vi du: Nguyen Van A\n" ">> ")
patient_age = input("\nNhap tuoi benh nhan (chi nhap so nguyen).\n"  "Vi du: 25\n"  ">> ")
patient_phone = input("\nNhap so dien thoai.\n"    "Vi du: 0987654321\n"">> ")
body_temperature = input("\nNhap nhiet do co the theo do C.\n""Vi du: 36.5\n"">> ")
heart_rate = input( "\nNhap nhip tim (BPM).\n" "Vi du: 72\n"">> ")
body_weight = input("\nNhap can nang theo kg.\n""Vi du: 60.5\n" ">> ")
blood_pressure = input( "\nNhap huyet ap.\n" "Vi du: 120/80\n"">> ")




patient_age = int(patient_age)
body_temperature = float(body_temperature)
heart_rate = int(heart_rate)
body_weight = float(body_weight)


print()
print("==========================================")
print("      PHIEU KHAM BENH DIEN TU")
print("==========================================")
print(f"Ma benh nhan      : {patient_id}")
print(f"Ho va ten         : {patient_name}")
print(f"Tuoi              : {patient_age}")
print(f"So dien thoai     : {patient_phone}")

print("------------------------------------------")

print(f"Nhiet do co the   : {body_temperature} do C")
print(f"Nhip tim          : {heart_rate} BPM")
print(f"Can nang          : {body_weight} kg")
print(f"Huyet ap          : {blood_pressure}")

print("==========================================")


# ==================================================
# KHOI LOG HE THONG (DANH CHO IT)
# ==================================================

print()
print("==========================================")
print("         SYSTEM DATA TYPE LOG")
print("==========================================")

print(f"patient_id        = {patient_id} | {type(patient_id)}")
print(f"patient_name      = {patient_name} | {type(patient_name)}")
print(f"patient_age       = {patient_age} | {type(patient_age)}")
print(f"patient_phone     = {patient_phone} | {type(patient_phone)}")
print(f"body_temperature  = {body_temperature} | {type(body_temperature)}")
print(f"heart_rate        = {heart_rate} | {type(heart_rate)}")
print(f"body_weight       = {body_weight} | {type(body_weight)}")
print(f"blood_pressure    = {blood_pressure} | {type(blood_pressure)}")

print("==========================================")
print("Cam on quy khach da su dung kiosk!")