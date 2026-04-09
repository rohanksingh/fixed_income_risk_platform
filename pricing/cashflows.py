def  generate_cashflows(face, coupon_rate, maturity_years , freq =2):
    """
    Generate bond cash flows 
    """
    
    periods = int(maturity_years * freq)
    coupon = face * coupon_rate / freq   
    
    cashflows = []
    
    for t in range(1, periods + 1): 
        if t == periods:
            cashflows.append(coupon + face)
        else:
            cashflows.append(coupon)
            
    return cashflows

