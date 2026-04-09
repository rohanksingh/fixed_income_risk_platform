from pricing.cashflows import generate_cashflows  

def duration(face, coupon_rate, ytm, maturity_years, freq=2):
    cashflows = generate_cashflows(face, coupon_rate, maturity_years, freq)
    r = ytm / freq 
    
    price = 0 
    weighted_sum = 0 
    
    for t , cf in enumerate(cashflows, start=1):
        pv = cf / (1 + r) ** t
        price += pv 
        weighted_sum += t * pv  
        
    macaulay = (weighted_sum / price) / freq   
    modified = macaulay / (1 + r)
    
    return macaulay, modified    



    