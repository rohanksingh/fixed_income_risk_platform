from pricing.bond_pricer import price_bond    

def shocked_price(face, coupon_rate, ytm , maturity_years, shock_bps, freq=2):
    
    """
    shock_bps: e.g. + 100 means + 100 bps
    """
    
    shocked_ytm = ytm + ( shock_bps/ 10000.0)
    return price_bond(face, coupon_rate, shocked_ytm, maturity_years, freq)

def scenario_analysis(face, coupon_rate, ytm , maturity_years, freq=2):
    base_price = price_bond(face, coupon_rate, ytm, maturity_years, freq)
    
    scenarios = { 
                "base": base_price, 
                "up_50bps": shocked_price(face, coupon_rate, ytm, maturity_years, 50, freq),
                "up_100bps": shocked_price(face, coupon_rate, ytm, maturity_years, 100, freq),
                "down_50bps": shocked_price(face, coupon_rate, ytm, maturity_years, -50, freq),
                "down_100bps": shocked_price(face, coupon_rate, ytm, maturity_years, -100, freq)
                }
    return scenarios