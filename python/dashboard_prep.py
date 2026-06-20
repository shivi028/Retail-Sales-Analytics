import pandas as pd

df = pd.read_csv("data/superstore.csv", encoding="latin1")

# convert date
df["Order Date"] = pd.to_datetime(df["Order Date"])
df["Ship Date"] = pd.to_datetime(df["Ship Date"])

# year
df["year"] = df["Order Date"].dt.year

# month
df["Month"] = df["Order Date"].dt.strftime("%b")

#profit Margin % 
df["Profit Margin %"] = ( df["Profit"] / df["Sales"]) * 100

# save
df.to_csv("data/superstore_final.csv", index=False)

print("Dashboard dataset ready")
print(df.head())