from pricing.cashflows import generate_cashflows   

def price_bond(face, coupon_rate, ytm, maturity_years, freq=2):
    
    cashflows = generate_cashflows(face, coupon_rate, maturity_years, freq)
    r = ytm /freq 
    
    price = 0.0 
    
    for t, cf in enumerate(cashflows, start =1):
        price += cf / (1 + r) ** t 
        
    return price  


