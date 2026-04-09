import pandas as pd      

def load_bonds(filepath):
    return pd.read_csv(filepath)

def load_curve(filepath):
    return pd.read_csv(filepath)


def load_bonds_from_db(engine):
    query = """
        SELECT bond_id, face, coupon_rate, ytm, maturity_years, freq
        FROM bonds_input
        ORDER BY bond_id 
    """
    
    return pd.read_sql(query, engine)
    
