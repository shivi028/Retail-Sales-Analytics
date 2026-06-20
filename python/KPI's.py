import pandas as pd
df = pd.read_csv('data/superstore.csv', encoding='latin1')

print("Total Sales : ", round(df['Sales'].sum(), 2))
print("Total Profit : ", round(df["Profit"].sum(), 2))
print("Total Orders : ", df["Order ID"].nunique())

print("Profit Margin : ", round( (df["Profit"].sum() / df["Sales"].sum())*100, 2 ), "%")