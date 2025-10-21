import pandas as pd
import os


os.makedirs("ecommerce_data/raw", exist_ok=True)
os.makedirs("ecommerce_data/processed", exist_ok=True)

data = {
    "Order_id": [101, 102, 105, 107, 121], 
    "customer_name": ["Vera", "Victor", "Oluwatobi", "Christy", "Dammy"],
    "product": ["Laptop", "mouse_pad", "PS5", "desktop", "notepad"],
    "quantity": [1, 3, 5, 1, 4],
    "price_per_item": [200, 340, 540, 700, 232],
    "shipping_cost": [24, 56, 67, 89, 23]
    
        }

df = pd.DataFrame(data)

raw_path = os.path.join("ecommerce_data", "raw", "ecommerce_sales.csv")
df.to_csv(raw_path, index=False)

print('Raw data successfully ingested in the raw folder')
print(df.head())