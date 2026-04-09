import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from risk.dv01 import dv01    
from pricing.bond_pricer import price_bond


def test_dv01():
    dv= dv01(1000, 0.05, 0.04, 5)
    print("Test dv01:", dv)
    
if __name__ == "__main__":
    test_dv01()
    
    
def test_pricing():
    priceng= price_bond(1000, 0.05, 0.04, 5)
    print("Pricing:", priceng)
    
if __name__ == "__main__":
    test_pricing()
    
    
    

 


