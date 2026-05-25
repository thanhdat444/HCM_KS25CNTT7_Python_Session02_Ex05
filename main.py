patient_name = input("Nhập họ và tên bệnh nhân: ");
patient_age = int(input("Nhập tuổi bệnh nhân: "));
spo2_level = int(input("Nhập chỉ số SpO2 (%) từ máy đo: "));
heart_rate = int(input("Nhập nhịp tim (nhịp/phút): "));
has_insurance = input("Bạn có thẻ BHYT không? (Vui lòng chỉ nhập 'yes' hoặc 'no'): ").lower();

if spo2_level < 90 or heart_rate > 120:
    triage_result = "BÁO ĐỘNG ĐỎ - CẤP CỨU KHẨN";
elif (90 <= spo2_level <= 95) or (100 <= heart_rate <= 120):
    triage_result = "BÁO ĐỘNG VÀNG - THEO DÕI SÁT";
else:
    triage_result = "KHÁM THƯỜNG";

base_fee = 500000;

if patient_age < 6 or patient_age >= 80:
    hospital_fee  = 0;
elif has_insurance == "yes":
    hospital_fee = base_fee * 0.5;
else:
    hospital_fee = base_fee;


# Phiếu Khám Bệnh Điện Tử
print("\n=================================================");
print("        PHIẾU KHÁM BỆNH ĐIỆN TỬ");
print("=================================================");
print("Họ và tên bệnh nhân :", patient_name);
print("Tuổi                :", patient_age);
print("SpO2                :", spo2_level, "%");
print("Nhịp tim            :", heart_rate, "nhip/phút");
print("Có BHYT             :", has_insurance);
print("-------------------------------------------------");
print("Kết quả   :",triage_result );
print("Tạm ứng viện phí     :", hospital_fee, "VND");
print("=================================================");


# SYSTEM LOG

print("\n=================================================")
print("                SYSTEM LOG")
print("=================================================")
print("patient_name  =", patient_name, "|", type(patient_name))
print("patient_age   =", patient_age, "|", type(patient_age))
print("spo2_level    =", spo2_level, "|", type(spo2_level))
print("heart_rate    =", heart_rate, "|", type(heart_rate))
print("has_insurance =", has_insurance, "|", type(has_insurance))
print("=================================================")