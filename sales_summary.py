import sqlite3
import pandas as pd
import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend
import matplotlib.pyplot as plt
import os

# Configuration
DB_NAME = 'sales_data.db'
OUTPUT_CHART = 'sales_summary_chart.png'

def setup_database():
    """Creates the database and populates it with sample data."""
    print(f"Setting up database: {DB_NAME}...")
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    # Create table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS sales (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            product TEXT NOT NULL,
            quantity INTEGER NOT NULL,
            price_per_unit REAL NOT NULL,
            sale_date TEXT NOT NULL
        )
    ''')
    
    # Sample data
    sample_data = [
        ('Laptop', 10, 1200.0, '2026-02-01'),
        ('Mouse', 50, 25.0, '2026-02-02'),
        ('Keyboard', 30, 45.0, '2026-02-03'),
        ('Monitor', 15, 300.0, '2026-02-04'),
        ('USB Cable', 100, 10.0, '2026-02-05'),
        ('Laptop', 5, 1200.0, '2026-02-06'),
        ('Monitor', 10, 300.0, '2026-02-07')
    ]
    
    # Clear existing data for a fresh run
    cursor.execute('DELETE FROM sales')
    
    cursor.executemany('''
        INSERT INTO sales (product, quantity, price_per_unit, sale_date)
        VALUES (?, ?, ?, ?)
    ''', sample_data)
    
    conn.commit()
    conn.close()
    print("Database setup complete.")

def analyze_and_visualize():
    """Queries the database and generates summary reports."""
    print("Analyzing sales data...")
    conn = sqlite3.connect(DB_NAME)
    
    # Use pandas to read the sql query
    query = "SELECT product, quantity, (quantity * price_per_unit) as revenue FROM sales"
    df = pd.read_sql_query(query, conn)
    
    # Calculate totals
    total_quantity = df['quantity'].sum()
    total_revenue = df['revenue'].sum()
    
    print("\n--- Basic Sales Summary ---")
    print(f"Total Quantity Sold: {total_quantity}")
    print(f"Total Revenue: ${total_revenue:,.2f}")
    print("-" * 27 + "\n")
    
    # Aggregating by product for the chart
    product_summary = df.groupby('product')['revenue'].sum().sort_values(ascending=False)
    print("Revenue per Product:")
    print(product_summary)
    
    # Visualization
    plt.figure(figsize=(10, 6))
    product_summary.plot(kind='bar', color='skyblue')
    plt.title('Total Revenue per Product')
    plt.xlabel('Product')
    plt.ylabel('Revenue ($)')
    plt.xticks(rotation=45)
    plt.tight_layout()
    
    # Save the chart
    plt.savefig(OUTPUT_CHART)
    print(f"\nBar chart saved as {OUTPUT_CHART}")
    
    conn.close()

if __name__ == "__main__":
    setup_database()
    analyze_and_visualize()
