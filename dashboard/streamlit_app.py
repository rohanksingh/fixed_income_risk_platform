import streamlit as st      
import pandas as pd      
from sqlalchemy import create_engine     


DB_URL = "postgresql+psycopg2://postgres:sUmitra%4012@localhost:5432/fixed_income_db"

# engine = create_engine("postgresql+psycopg2://postgres:sUmitra%4012@localhost:5432/asset_mgmt_demo")

engine = create_engine(DB_URL)

st.title("Fixed Income Risk Analytics Dashboard")

query = "SELECT * FROM bond_analytics"
df = pd.read_sql(query, engine)

st.subheader("Bond Analytics Results")
st.dataframe(df)

if not df.empty:
    if "bond_id" in df.columns and "spread" in df.columns:
        st.subheader("Spread by Bond")
        chart_df = df.set_index("bond_id")[["spread"]]
        st.bar_chart(chart_df)

    if "bond_id" in df.columns and "price" in df.columns:
        st.subheader("Price by Bond")
        chart_df = df.set_index("bond_id")[["price"]]
        st.bar_chart(chart_df)