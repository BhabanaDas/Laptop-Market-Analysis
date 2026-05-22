import pandas as pd
import matplotlib.pyplot as plt

try:
    # 1. Load the dataset
    df = pd.read_csv('laptop_price.csv', encoding='latin-1')
    print("✅ Dataset loaded successfully!")
    
    # 2. Convert column names to lowercase to make coding easier
    df.columns = df.columns.str.lower()
    
    # 3. Handle data formatting issues (Remove 'GB' from RAM and 'kg' from weight)
    if 'ram' in df.columns and df['ram'].dtype == 'object':
        df['ram'] = df['ram'].str.replace('GB', '').astype(int)
    if 'weight' in df.columns and df['weight'].dtype == 'object':
        df['weight'] = df['weight'].str.replace('kg', '').astype(float)
        
    # 4. Currency conversion: Create a new price column in Indian Rupees (INR)
    # The dataset uses 'price_euros' by default
    if 'price_euros' in df.columns:
        df['price_inr'] = df['price_euros'] * 90  
    
    print("\n--- Quick Peak at Cleaned Data ---")
    print(df[['company', 'typename', 'ram', 'price_inr']].head())

    # 5. Insight: Find the average price of laptops by Company
    print("\n--- Average Price by Brand (INR) ---")
    brand_avg = df.groupby('company')['price_inr'].mean().sort_values(ascending=False)
    print(brand_avg.head(10))

    # 6. Visualization: Save a clear bar chart
    plt.figure(figsize=(10, 5))
    brand_avg.head(10).plot(kind='bar', color='royalblue')
    plt.title('Top 10 Most Expensive Laptop Brands on Average (INR)')
    plt.ylabel('Price in INR')
    plt.xlabel('Company')
    plt.xticks(rotation=45)
    plt.tight_layout()
    
    # Save the output visualization directly to your folder
    plt.savefig('brand_price_chart.png')
    print("\n📊 Success! Chart saved as 'brand_price_chart.png'")

except FileNotFoundError:
    print("❌ Error: 'laptop_price.csv' was not found in this folder. Double check your file name!")
except Exception as e:
    print(f"❌ An error occurred: {e}")