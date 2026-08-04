orders = [
    {"id": "DH01", "total": "12500000", "discount_code": "VIP10", "is_vip": True},
    {"id": "DH02", "total": "450000", "discount_code": "INVALID", "is_vip": False},
    {"id": "DH03", "total": "ABC_ERROR", "discount_code": "", "is_vip": False},
    {"id": "DH04", "total": "8500000", "discount_code": "VIP20", "is_vip": True}
]

def safe_process_invoice(order_id, raw_total, discount_code, is_vip):
    try:
        total = float(raw_total)
        discount_amount = 0
        discount_display = "CK: 0"
        
        if discount_code == "VIP10":
            discount_amount = total * 0.1
            discount_display = f"CK (VIP10): {int(discount_amount):,}"
        elif discount_code == "VIP20":
            discount_amount = total * 0.2
            discount_display = f"CK (VIP20): {int(discount_amount):,}"
            
        subtotal = total - discount_amount
        vat = subtotal * 0.1
        final_total = subtotal + vat
        
        category = "HÓA ĐƠN LỚN (VIP)" if final_total >= 10000000 else "HÓA ĐƠN THƯỜNG"
        
        total_str = f"{int(total):,}"
        vat_str = f"{int(vat):,}"
        final_total_str = f"{int(final_total):,}"
        
        print(f"[{order_id}] Tiền hàng: {total_str} | {discount_display} | VAT 10%: {vat_str} -> Tổng: {final_total_str} VNĐ [{category}]")
        
    except ValueError:
        print(f"Xử lý lỗi [{order_id}]: Số tiền '{raw_total}' không hợp lệ! Bỏ qua đơn hàng.")

print("BÁO CÁO XỬ LÝ HÓA ĐƠN AN TOÀN (TRY-EXCEPT & VAT)")
for order in orders:
    safe_process_invoice(order["id"], order["total"], order["discount_code"], order["is_vip"])