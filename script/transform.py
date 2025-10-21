import pandas as pd
import os


raw_path= os.path.join("data", "raw", "ecommerce_sales.csv")
processed_path= os.path.join("data", "processed", "ecommerce_sales_cleaned.csv")

df = pd.read_csv(raw_path)

df['total_cost'] = (df['quantity'] * df['price_per_item']) + df['shipping_cost']

df['total_discount'] = df['total_cost'].apply(lambda x: x * 0.1 if x > 250 else 0)

df['total_discount'] = df['total_discount'].round(2)

print(df.head())


#loading the transformed data to processed folder
df.to_csv(processed_path, index=False)

print('You have successfully transformes and load your csv set')