import os
import matplotlib.pyplot as plt
import pandas as pd

    # 1. Load dataset
df = pd.read_csv("laptop_price.csv", encoding="latin-1")
df.columns = df.columns.str.lower()
    
    #2. Clean up RAM and weight columns
if df["ram"].dtype == "object":
       df["ram"] = df["ram"].astype(str).str.replace("GB", "").astype(int)
if df["weight"].dtype == "object":
       df["weight"] = df["weight"].astype(str).str.replace("kg", "").astype(float)

    # 3. Conversion to INR
df["price_inr"] = df["price_euros"] * 90  
    
print(" Cleaned Data:")
print(df[["company", "typename", "ram", "price_inr"]].head())

    # 4. Aggregate average price by brand
brand_avg = df.groupby("company")["price_inr"].mean().sort_values(ascending=False)
print("\n Average Price by Brand (INR) ")
print(brand_avg.head(10))

    # 5.Plot top 10 brands
plt.figure(figsize=(10, 5))
brand_avg.head(10).plot(kind="bar", color="royalblue")
plt.title("Top 10 Most Expensive Laptop Brands on Average (INR)")
plt.ylabel("Price in INR")
plt.xlabel("Company")
plt.xticks(rotation=45)
plt.tight_layout()
    
    #6. Plot visualization
plt.savefig("brand_price_chart.png")
print("\n Success! Chart saved as 'brand_price_chart.png'")
