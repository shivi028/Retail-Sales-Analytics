import sqlite3 
import pandas as pd

conn = sqlite3.connect('data/superstore.db')

query1 = """
    SELECT State, ROUND(SUM(Sales), 2) AS Total_Sales
    FROM orders
    GROUP BY State
    ORDER BY Total_Sales DESC
    LIMIT 10;
"""

query2 = """
    SELECT State, ROUND(SUM(Profit), 2) AS Total_Profit 
    FROM orders
    GROUP BY State
    ORDER BY Total_profit DESC
    LIMIT 10;
"""

query3 = """
    SELECT State, ROUND(SUM(Profit), 2) AS Total_Profit 
    FROM orders
    GROUP BY State
    ORDER BY Total_profit ASC
    LIMIT 10;
"""

query4 = """
    SELECT State, ROUND(AVG(Discount)*100, 2) as Avg_Discount_Percent
    FROM orders 
    GROUP BY State
    ORDER BY Avg_Discount_Percent DESC
    LIMIT 10;
"""

query5 = """
    SELECT Category, 
    ROUND(SUM(Sales), 2) AS Total_Sales,
    ROUND(SUM(Profit), 2) AS Total_Profit
    FROM orders
    GROUP BY Category
    ORDER BY Total_Profit DESC
"""

query6 = """
    SELECT Category, [Sub-Category], 
    ROUND(SUM(Sales), 2) AS Total_Sales,
    ROUND(SUM(Profit), 2) AS Total_Profit
    FROM orders
    GROUP BY Category, [Sub-Category]
    ORDER BY Total_Profit ASC;
"""

df = pd.read_sql(query6, conn)



print(df)
conn.close()