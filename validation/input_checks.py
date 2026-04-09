def validate_bond_row(row):
    errors = []
    
    if row["face"] < 0:
        errors.append("FACE_MUST_BE_POSITIVE")
        
    
    if row["coupon_rate"] < 0:
        errors.append("COUPON_RATE_CANNOT_BE_NEGATIVE")
    
    if row["ytm"] < 0:
        errors.append("YTM_CANNOT_BE_NEGATIVE")
    
    if row["maturity_years"] <= 0:
        errors.append("MATURITY_MUST_BE_POSTIVE")
        
    if row["freq"] not in [1,2,4,12]:
        errors.append("INVALID_PAYMENT_FREQUENCY")
        
    return errors