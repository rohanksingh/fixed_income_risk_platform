import numpy as np       

def interpolate_yield(target_maturity, maturities, yields):
    return np.interp(target_maturity, maturities, yields)


