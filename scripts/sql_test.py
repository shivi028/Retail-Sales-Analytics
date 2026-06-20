import sqlite3
import pandas as pd

conn = sqlite3.connect("data/superstore.db")

query = """ 
    SELECT * FROM orders LIMIT 5
 """

df = pd.read_sql(query, conn)

print(df)
conn.close()