"""
Core inventory calculation logic
"""
import pandas as pd
from datetime import datetime, timedelta
from typing import Dict, List, Tuple
import logging
from config import *

logger = logging.getLogger(__name__)


class InventoryCalculator:
    """Calculate cumulative inventory based on Onhand, Coming, and Sales data"""
    
    def __init__(self, excel_file: str):
        self.excel_file = excel_file
        self.onhand_df = None
        self.coming_df = None
        self.sales_df = None
        
    def load_data(self) -> bool:
        """Load data from Excel sheets"""
        try:
            logger.info(f"Loading data from {self.excel_file}")
            
            # Read all sheets
            with pd.ExcelFile(self.excel_file) as xls:
                # Check if required sheets exist
                required_sheets = [SHEET_ONHAND, SHEET_COMING, SHEET_SALES]
                available_sheets = xls.sheet_names
                
                for sheet in required_sheets:
                    if sheet not in available_sheets:
                        logger.error(f"Required sheet '{sheet}' not found in Excel file")
                        return False
                
                # Load sheets
                self.onhand_df = pd.read_excel(xls, sheet_name=SHEET_ONHAND)
                self.coming_df = pd.read_excel(xls, sheet_name=SHEET_COMING)
                self.sales_df = pd.read_excel(xls, sheet_name=SHEET_SALES)
            
            logger.info(f"Loaded: {len(self.onhand_df)} onhand, {len(self.coming_df)} coming, {len(self.sales_df)} sales records")
            return True
            
        except Exception as e:
            logger.error(f"Error loading data: {str(e)}")
            return False
    
    def validate_data(self) -> bool:
        """Validate data structure and content"""
        try:
            # Validate Onhand
            if ONHAND_COLS['sku'] not in self.onhand_df.columns or ONHAND_COLS['qty'] not in self.onhand_df.columns:
                logger.error(f"Onhand sheet missing required columns: {ONHAND_COLS['sku']}, {ONHAND_COLS['qty']}")
                return False
            
            # Validate Coming
            required_coming = [COMING_COLS['sku'], COMING_COLS['qty'], COMING_COLS['eta_date']]
            if not all(col in self.coming_df.columns for col in required_coming):
                logger.error(f"Coming sheet missing required columns: {required_coming}")
                return False
            
            # Validate Sales
            required_sales = [SALES_COLS['sku'], SALES_COLS['qty'], SALES_COLS['delivery_date']]
            if not all(col in self.sales_df.columns for col in required_sales):
                logger.error(f"Sales sheet missing required columns: {required_sales}")
                return False
            
            logger.info("Data validation passed")
            return True
            
        except Exception as e:
            logger.error(f"Error validating data: {str(e)}")
            return False
    
    def prepare_data(self):
        """Prepare and normalize data for calculation"""
        # Prepare Onhand - use today's date if no date column
        today = pd.Timestamp.now().normalize()
        
        if ONHAND_COLS['date'] in self.onhand_df.columns:
            self.onhand_df['Date'] = pd.to_datetime(self.onhand_df[ONHAND_COLS['date']])
        else:
            self.onhand_df['Date'] = today
        
        self.onhand_df['SKU'] = self.onhand_df[ONHAND_COLS['sku']].astype(str)
        self.onhand_df['Qty'] = pd.to_numeric(self.onhand_df[ONHAND_COLS['qty']], errors='coerce').fillna(0)
        self.onhand_df['Type'] = 'Onhand'
        
        # Prepare Coming
        self.coming_df['Date'] = pd.to_datetime(self.coming_df[COMING_COLS['eta_date']])
        self.coming_df['SKU'] = self.coming_df[COMING_COLS['sku']].astype(str)
        self.coming_df['Qty'] = pd.to_numeric(self.coming_df[COMING_COLS['qty']], errors='coerce').fillna(0)
        self.coming_df['Type'] = 'Coming'
        
        # Prepare Sales (negative quantity)
        self.sales_df['Date'] = pd.to_datetime(self.sales_df[SALES_COLS['delivery_date']])
        self.sales_df['SKU'] = self.sales_df[SALES_COLS['sku']].astype(str)
        self.sales_df['Qty'] = -pd.to_numeric(self.sales_df[SALES_COLS['qty']], errors='coerce').fillna(0)
        self.sales_df['Type'] = 'Sales'
        
        logger.info("Data preparation completed")
    
    def calculate_inventory(self) -> pd.DataFrame:
        """Calculate cumulative inventory for all SKUs over time"""
        # Combine all transactions
        transactions = pd.concat([
            self.onhand_df[['Date', 'SKU', 'Qty', 'Type']],
            self.coming_df[['Date', 'SKU', 'Qty', 'Type']],
            self.sales_df[['Date', 'SKU', 'Qty', 'Type']]
        ], ignore_index=True)
        
        # Remove rows with invalid dates or SKUs
        transactions = transactions.dropna(subset=['Date', 'SKU'])
        
        # Sort by SKU and Date
        transactions = transactions.sort_values(['SKU', 'Date', 'Type'])
        
        logger.info(f"Processing {len(transactions)} total transactions")
        
        # Calculate cumulative inventory for each SKU
        results = []
        
        for sku in transactions['SKU'].unique():
            sku_data = transactions[transactions['SKU'] == sku].copy()
            
            # Calculate cumulative sum
            sku_data['Available Stock'] = sku_data['Qty'].cumsum()
            
            # Add to results
            for _, row in sku_data.iterrows():
                results.append({
                    'Date': row['Date'],
                    'SKU': row['SKU'],
                    'Qty': row['Qty'],
                    'Available Stock': row['Available Stock']
                })
        
        # Create result dataframe
        result_df = pd.DataFrame(results)
        
        # Sort by Date and SKU
        result_df = result_df.sort_values(['Date', 'SKU'])
        
        logger.info(f"Calculated inventory for {len(result_df)} records")
        
        return result_df
    
    def write_results(self, result_df: pd.DataFrame) -> bool:
        """Write results back to Excel"""
        try:
            logger.info(f"Writing {len(result_df)} results to {SHEET_RESULT} sheet")
            
            # Load existing workbook
            with pd.ExcelWriter(self.excel_file, engine='openpyxl', mode='a', if_sheet_exists='replace') as writer:
                result_df.to_excel(writer, sheet_name=SHEET_RESULT, index=False)
            
            logger.info("Results written successfully")
            return True
            
        except Exception as e:
            logger.error(f"Error writing results: {str(e)}")
            return False
    
    def process(self) -> bool:
        """Main processing pipeline"""
        try:
            # Load data
            if not self.load_data():
                return False
            
            # Validate data
            if not self.validate_data():
                return False
            
            # Prepare data
            self.prepare_data()
            
            # Calculate inventory
            result_df = self.calculate_inventory()
            
            # Write results
            if not self.write_results(result_df):
                return False
            
            logger.info("Processing completed successfully")
            return True
            
        except Exception as e:
            logger.error(f"Error in processing: {str(e)}")
            return False


def calculate_inventory(excel_file: str) -> bool:
    """Convenience function to calculate inventory"""
    calculator = InventoryCalculator(excel_file)
    return calculator.process()
