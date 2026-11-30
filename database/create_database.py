import pandas as pd
import sqlite3
import os

# Database folder
db_folder = "database"
os.makedirs(db_folder, exist_ok=True)

# CSV file path
csv_file = "data/sales_data.csv"

# Database path
db_file = os.path.join(db_folder, "sales.db")

# Read CSV
df = pd.read_csv(csv_file)

# Connect to SQLite
conn = sqlite3.connect(db_file)

# Create table and insert data
df.to_sql("sales", conn, if_exists="replace", index=False)

print("Database created successfully!")
print(f"Database saved at: {db_file}")

# Display first 5 rows
print("\nFirst 5 Records:")
print(df.head())

conn.close()