from curve.yield_curve import interpolate_yield 

def treasury_spread(bond_ytm, bond_maturity, treasury_maturities, treasury_yields):
    benchmark_yield = interpolate_yield(bond_maturity, treasury_maturities, treasury_yields)
    spread = bond_ytm - benchmark_yield 
    return benchmark_yield , spread
    
    