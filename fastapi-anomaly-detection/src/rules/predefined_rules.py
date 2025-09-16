def flag_suspicious_pharmacy(pharmacy_data):
    # Example rule: Flag if the pharmacy has a high number of complaints
    if pharmacy_data['complaints'] > 10:
        return True
    return False

def flag_suspicious_supplier(supplier_data):
    # Example rule: Flag if the supplier has a low rating
    if supplier_data['rating'] < 3:
        return True
    return False

def flag_suspicious_brand(brand_data):
    # Example rule: Flag if the brand has been recalled multiple times
    if brand_data['recalls'] > 2:
        return True
    return False