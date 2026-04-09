
def validate_analytics_output(price, macaulay_duration, modified_duration, convexity, dv01):
    
    errors = []
    
    if price <= 0:
        errors.append("INVALID_PRICE")
        
    if macaulay_duration <=0:
        errors.append("INVALID_MODIFIED_DURATION")
        
    if modified_duration <= 0:
        errors.append("INVALID_CONVEXITY")
        
    if dv01 < 0:
        errors.append("INVALID_DV01")
        
    return errors

