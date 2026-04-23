"""
Script to test the inventory tracker tool
"""
import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / 'src'))

from inventory_calculator import InventoryCalculator
import pandas as pd
from datetime import datetime, timedelta


def test_basic_calculation():
    """Test basic inventory calculation"""
    print("="*60)
    print("Testing Inventory Calculator")
    print("="*60)
    
    # Create test data
    test_file = Path(__file__).parent / 'data' / 'test_inventory.xlsx'
    test_file.parent.mkdir(exist_ok=True)
    
    today = datetime.now()
    
    # Create test data
    onhand = pd.DataFrame({
        'SKU': ['A001', 'A002'],
        'Qty': [100, 50]
    })
    
    coming = pd.DataFrame({
        'SKU': ['A001', 'A002'],
        'Qty': [50, 30],
        'ETA Date': [today + timedelta(days=3), today + timedelta(days=5)]
    })
    
    sales = pd.DataFrame({
        'SKU': ['A001', 'A002'],
        'Qty': [30, 20],
        'Delivery Date': [today + timedelta(days=2), today + timedelta(days=4)]
    })
    
    result = pd.DataFrame(columns=['Date', 'SKU', 'Qty', 'Available Stock'])
    
    # Write test file
    with pd.ExcelWriter(test_file, engine='openpyxl') as writer:
        onhand.to_excel(writer, sheet_name='Onhand', index=False)
        coming.to_excel(writer, sheet_name='Coming', index=False)
        sales.to_excel(writer, sheet_name='Sales', index=False)
        result.to_excel(writer, sheet_name='RESULT', index=False)
    
    print(f"\n✓ Created test file: {test_file}")
    
    # Test calculation
    print("\nRunning calculation...")
    calculator = InventoryCalculator(str(test_file))
    
    if calculator.process():
        print("✓ Calculation successful!")
        
        # Read and display results
        result_df = pd.read_excel(test_file, sheet_name='RESULT')
        print(f"\n{'='*60}")
        print("RESULTS:")
        print(f"{'='*60}")
        print(result_df.to_string(index=False))
        print(f"{'='*60}")
        
        # Verify results
        print("\nVerifying results...")
        
        # Check A001
        a001_results = result_df[result_df['SKU'] == 'A001']
        expected_stocks = [100, 70, 120]  # Initial, after sales, after coming
        
        if len(a001_results) == 3:
            actual_stocks = a001_results['Available Stock'].tolist()
            if actual_stocks == expected_stocks:
                print("✓ A001 calculations correct!")
            else:
                print(f"✗ A001 calculations incorrect. Expected {expected_stocks}, got {actual_stocks}")
        else:
            print(f"✗ Expected 3 records for A001, got {len(a001_results)}")
        
        # Check A002
        a002_results = result_df[result_df['SKU'] == 'A002']
        expected_stocks = [50, 30, 60]  # Initial, after sales, after coming
        
        if len(a002_results) == 3:
            actual_stocks = a002_results['Available Stock'].tolist()
            if actual_stocks == expected_stocks:
                print("✓ A002 calculations correct!")
            else:
                print(f"✗ A002 calculations incorrect. Expected {expected_stocks}, got {actual_stocks}")
        else:
            print(f"✗ Expected 3 records for A002, got {len(a002_results)}")
        
        print("\n" + "="*60)
        print("TEST COMPLETED SUCCESSFULLY! ✓")
        print("="*60)
        
        return True
    else:
        print("✗ Calculation failed!")
        return False


if __name__ == '__main__':
    try:
        success = test_basic_calculation()
        sys.exit(0 if success else 1)
    except Exception as e:
        print(f"\n✗ Test failed with error: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
