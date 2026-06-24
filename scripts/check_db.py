import sqlite3
import pandas as pd

conn = sqlite3.connect(
    "bluestock_mf.db"
)

query = """
SELECT *
FROM fact_nav
LIMIT 10
"""

df = pd.read_sql(query, conn)

print(df)