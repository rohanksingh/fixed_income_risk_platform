from pricing.bond_pricer import price_bond    

def dv01(face, coupon_rate, ytm , maturity_years, freq=2, bump=0.0001):
    """
    Compute DV01 using finite difference. 
    bump = 1 basis point = 0.0001
    """
    
    base_price = price_bond(face, coupon_rate, ytm, maturity_years, freq)
    bumped_price = price_bond(face, coupon_rate, ytm + bump, maturity_years, freq)
    
    return (base_price - bumped_price) 

 

