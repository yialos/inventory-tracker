"""
Configuration file for Inventory Tracker
"""

# Sheet names
SHEET_ONHAND = "Onhand"
SHEET_COMING = "Coming"
SHEET_SALES = "Sales"
SHEET_RESULT = "RESULT"

# Column names for Onhand sheet
ONHAND_COLS = {
    'sku': 'SKU',
    'qty': 'Qty',
    'date': 'Date'  # Optional
}

# Column names for Coming sheet
COMING_COLS = {
    'sku': 'SKU',
    'qty': 'Qty',
    'eta_date': 'ETA Date'
}

# Column names for Sales sheet
SALES_COLS = {
    'sku': 'SKU',
    'qty': 'Qty',
    'delivery_date': 'Delivery Date'
}

# Result sheet columns
RESULT_COLS = ['Date', 'SKU', 'Qty', 'Available Stock']

# File watcher settings
WATCH_INTERVAL = 1  # seconds
DEBOUNCE_DELAY = 2  # seconds - wait before processing after last change

# Logging
LOG_FILE = "logs/inventory_tracker.log"
LOG_LEVEL = "INFO"
