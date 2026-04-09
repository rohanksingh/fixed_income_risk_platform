from pricing.cashflows import generate_cashflows    

def convexity(face, coupon_rate, ytm , maturity_years, freq=2):
    cashflows = generate_cashflows(face, coupon_rate, maturity_years, freq)
    r = ytm / freq   
    
    price = 0
    convexity_sum = 0 
    
    for t , cf in enumerate(cashflows, start=1):
        pv = cf / (1 + r)** t     
        price += pv     
        convexity_sum  += cf * t * ( t + 1) / (1 + r) ** ( t + 2)
        
        
    convexity = convexity_sum / (price * freq ** 2)       
    
    return convexity        

