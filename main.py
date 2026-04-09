import pandas as pd     

from pricing.bond_pricer import price_bond    
from risk.duration import duration  
from risk.convexity import convexity
from risk.dv01 import dv01  
from risk.scenarios import scenario_analysis
from analytics.spread_analytics import treasury_spread  
from utils.data_loader import load_bonds, load_curve , load_bonds_from_db
from validation.input_checks import validate_bond_row   
from validation.output_checks import validate_analytics_output 
from db.connection import engine    



def main():
    bonds_csv_df = load_bonds("C:/Users/rohan/fixed_income_risk_platform/data/sample_bonds.csv")
    curve_df = load_curve("C:/Users/rohan/fixed_income_risk_platform/data/treasury_curve.csv")
    
    bonds_csv_df.to_sql("bonds_input", engine, if_exists="replace", index=False)
    print("Loaded CSV data into bonds_input table.")
    
    bonds_df = load_bonds_from_db(engine)
    
    treasury_maturities = curve_df["maturity"].tolist()
    treasury_yields = curve_df["yield"].tolist()
    
    
    results = []
    exceptions = []
    
    for _, row in bonds_df.iterrows():
        input_errors = validate_bond_row(row)
        
        if input_errors:
            exceptions.append({
                "bond_id": row.get("bond_id", "UNKNOWN"),
                "stage": "INPUT_VALIDATION",
                "errors": ",".join(input_errors)
            })
            continue
        bond_id = row["bond_id"]
        face = row["face"]
        coupon_rate = row["coupon_rate"]
        ytm = row["ytm"]
        maturity_years = row["maturity_years"]
        freq = int(row["freq"])
        # bump= 0.0001
        
        
        price = price_bond(face, coupon_rate, ytm, maturity_years, freq)
        mac_dur, mod_dur = duration(face, coupon_rate, ytm, maturity_years, freq)
        conv= convexity(face, coupon_rate, ytm, maturity_years, freq)
        bond_dv01= dv01(face, coupon_rate, ytm, maturity_years, freq)
        
        benchmark_yield, spread = treasury_spread(
            ytm, maturity_years, treasury_maturities, treasury_yields
        )
        
        scenarios = scenario_analysis(face, coupon_rate, ytm, maturity_years, freq)
        
        output_errors = validate_analytics_output(price, mac_dur, mod_dur, conv, bond_dv01)
        
        if output_errors:
            exceptions.append({
                "bond_id": bond_id,
                "stage": "OUTPUT_VALIDATION",
                "errors": ",".join(output_errors)
            })
        
        results.append({
            "bond_id": bond_id,
            "price": round(price, 4),
            "macaulay_duration": round(mac_dur, 4),
            "modified_duration": round(mod_dur,4),
            "convexity": round(conv, 4),
            "dv01": round(float(spread),6),
            "benchmark_yield": round(float(benchmark_yield), 4),
            "spread": round(float(spread),6),
            "price_up_100bps": round(scenarios["up_100bps"], 4),
            "price_down_100bps": round(scenarios["down_100bps"],4),
            
        })
        
    results_df = pd.DataFrame(results)
    exceptions_df= pd.DataFrame(exceptions)
    
    if not results_df.empty:
        results_df.to_sql("bond_analytics", engine, if_exists="replace", index=False)
        print("Saved analytics results to bond_analytics table.")
        print("\n=== ANALYTICS RESULTS ===")
        print(results_df)

    if not exceptions_df.empty:
        exceptions_df.to_sql("bond_exceptions", engine, if_exists="replace", index=False)
        print("Saved exceptions to bond_exceptions table.")
        print("\n=== EXCEPTIONS ===")
        print(exceptions_df)
    else:
        print("\nNo exceptions found.")

    # for r in results:
    #     print(r)
        
if __name__== "__main__":
    main()
        


