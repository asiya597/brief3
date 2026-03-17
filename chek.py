# chek.py
import pandas as pd
from sqlalchemy import create_engine



# --- Création dyal engine SQLAlchemy --

engine = create_engine("postgresql+psycopg2://postgres:assia123@localhost:5432/superstoree_db")

# --- Fonction bach njib table men PostgreSQL ---
def lire_table(nom_table):
    try:
        df = pd.read_sql(f"SELECT * FROM {nom_table}", engine)
        print(f"✅ Table {nom_table} jbat b succès")
        return df
    except Exception as e:
        print(f"❌ Erreur {nom_table}: {e}")
        return None

# --- N9raw les 4 tables ---
df_orders = lire_table("orders")
df_products = lire_table("products")
df_customers = lire_table("customers")
df_regions = lire_table("regions")

# --- Affichage Top 5 Orders ---
if df_orders is not None:
    print("\n--- Top 5 Orders ---")
    print(df_orders.head())
else:
    print("\n❌ df_orders ma t7ddach, m3andnach data bach n'affichi")