import pandas as pd
import sqlite3

df = pd.read_csv("data/superstore.csv", encoding="latin1")

conn = sqlite3.connect("data/superstore.db")   #use .db extension here

df.to_sql("orders", conn, if_exists="replace", index=False)

print("Database created successfully")
conn.close()

# print(df.head())

# print("\nShape : ")
# print(df.shape)

# print("\nColumns : ")
# print(df.columns.tolist())

