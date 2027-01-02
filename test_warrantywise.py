
def calculate_warranty_status(expiry_date, today):
    if expiry_date < today:
        return "Expired"
    elif expiry_date == today:
        return "Expires Today"
    else:
        return "Active"


print(calculate_warranty_status("2027-01-10", "2027-01-02"))
print(calculate_warranty_status("2026-12-20", "2027-01-02"))
print(calculate_warranty_status("2027-01-02", "2027-01-02"))
