"""
Script to create Excel template with sample data
"""
import pandas as pd
from datetime import datetime, timedelta
from pathlib import Path

def create_template():
    """Create Excel template with sample data"""
    
    # Sample data for Onhand
    onhand_data = {
        'SKU': ['SKU001', 'SKU002', 'SKU003', 'SKU004', 'SKU005'],
        'Qty': [100, 50, 200, 75, 150]
    }
    
    # Sample data for Coming
    today = datetime.now()
    coming_data = {
        'SKU': ['SKU001', 'SKU002', 'SKU003', 'SKU001', 'SKU004'],
        'Qty': [50, 100, 30, 80, 60],
        'ETA Date': [
            today + timedelta(days=3),
            today + timedelta(days=5),
            today + timedelta(days=7),
            today + timedelta(days=10),
            today + timedelta(days=4)
        ]
    }
    
    # Sample data for Sales
    sales_data = {
        'SKU': ['SKU001', 'SKU002', 'SKU003', 'SKU001', 'SKU005'],
        'Qty': [30, 20, 50, 40, 25],
        'Delivery Date': [
            today + timedelta(days=2),
            today + timedelta(days=4),
            today + timedelta(days=6),
            today + timedelta(days=8),
            today + timedelta(days=3)
        ]
    }
    
    # Create DataFrames
    df_onhand = pd.DataFrame(onhand_data)
    df_coming = pd.DataFrame(coming_data)
    df_sales = pd.DataFrame(sales_data)
    
    # Create empty RESULT sheet
    df_result = pd.DataFrame(columns=['Date', 'SKU', 'Qty', 'Available Stock'])
    
    # Create Excel file
    output_file = Path(__file__).parent / 'data' / 'inventory_template.xlsx'
    output_file.parent.mkdir(exist_ok=True)
    
    with pd.ExcelWriter(output_file, engine='openpyxl') as writer:
        df_onhand.to_excel(writer, sheet_name='Onhand', index=False)
        df_coming.to_excel(writer, sheet_name='Coming', index=False)
        df_sales.to_excel(writer, sheet_name='Sales', index=False)
        df_result.to_excel(writer, sheet_name='RESULT', index=False)
    
    print(f"✓ Template created: {output_file}")
    print(f"\nSample data included:")
    print(f"  - Onhand: {len(df_onhand)} records")
    print(f"  - Coming: {len(df_coming)} records")
    print(f"  - Sales: {len(df_sales)} records")
    print(f"\nYou can now use this file to test the Inventory Tracker!")

if __name__ == '__main__':
    create_template()
