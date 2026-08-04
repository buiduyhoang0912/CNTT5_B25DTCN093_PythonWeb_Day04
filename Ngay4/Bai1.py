raw_registers = [
    {"name": "  Nguyen Van An  ", "email": "an.nguyen@gmail.com", "phone": "0987654321"},
    {"name": "Tran Thi Bich", "email": "bich_gmail.com", "phone": "0912345678"},
    {"name": "Le Hoang Cuong", "email": "cuong@rikkei.edu.vn", "phone": "0123456789"},
    {"name": "  Pham Minh Dung ", "email": "dung@gmail.com  ", "phone": "0355667788"}
]

def validate_registration_input(name, email, phone):
    name_cleaned = name.strip()
    email_cleaned = email.strip().lower()
    phone_cleaned = phone.strip()
    
    if "@" not in email_cleaned:
        return name_cleaned, email_cleaned, phone_cleaned, "KHÔNG HỢP LỆ (Thiếu '@')"
        
    valid_prefixes = ["03", "05", "07", "08", "09"]
    is_valid_phone = (len(phone_cleaned) == 10 and 
                      phone_cleaned.isdigit() and 
                      phone_cleaned[:2] in valid_prefixes)
                      
    if not is_valid_phone:
        return name_cleaned, email_cleaned, phone_cleaned, "KHÔNG HỢP LỆ (Sai đầu số VN)"
        
    return name_cleaned, email_cleaned, phone_cleaned, "HỢP LỆ"

print("BÁO CÁO CHUẨN HÓA & VALIDATE THÔNG TIN ĐĂNG KÝ")
for i, user in enumerate(raw_registers, 1):
    name_out, email_out, phone_out, status = validate_registration_input(user["name"], user["email"], user["phone"])
    print(f"[{i}] {name_out} | Email: {email_out} | SĐT: {phone_out} -> Trạng thái: {status}")