from sqlalchemy import create_engine       

DB_URL = "postgresql+psycopg2://postgres:sUmitra%4012@localhost:5432/fixed_income_db"

# engine = create_engine("postgresql+psycopg2://postgres:sUmitra%4012@localhost:5432/asset_mgmt_demo")

engine = create_engine(DB_URL)

print("Connection Successfull")