"""
Main entry point for Inventory Tracker
"""
import sys
import argparse
import logging
from pathlib import Path
from file_watcher import watch_file
from inventory_calculator import calculate_inventory
from config import LOG_FILE, LOG_LEVEL


def setup_logging():
    """Setup logging configuration"""
    # Create logs directory if not exists
    log_dir = Path(LOG_FILE).parent
    log_dir.mkdir(exist_ok=True)
    
    # Configure logging
    logging.basicConfig(
        level=getattr(logging, LOG_LEVEL),
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler(LOG_FILE, encoding='utf-8'),
            logging.StreamHandler(sys.stdout)
        ]
    )


def main():
    """Main function"""
    parser = argparse.ArgumentParser(
        description='Inventory Tracker - Real-time inventory calculation from Excel',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Watch file for changes (real-time mode)
  python main.py --file inventory.xlsx
  
  # Run calculation once and exit
  python main.py --file inventory.xlsx --once
  
  # Specify custom log level
  python main.py --file inventory.xlsx --log-level DEBUG
        """
    )
    
    parser.add_argument(
        '--file',
        type=str,
        required=True,
        help='Path to Excel file to monitor'
    )
    
    parser.add_argument(
        '--once',
        action='store_true',
        help='Run calculation once and exit (no file watching)'
    )
    
    parser.add_argument(
        '--log-level',
        type=str,
        choices=['DEBUG', 'INFO', 'WARNING', 'ERROR'],
        default=LOG_LEVEL,
        help='Logging level'
    )
    
    args = parser.parse_args()
    
    # Setup logging
    setup_logging()
    logger = logging.getLogger(__name__)
    
    # Validate file exists
    excel_file = Path(args.file).resolve()
    if not excel_file.exists():
        print(f"Error: File not found: {excel_file}")
        sys.exit(1)
    
    if not excel_file.suffix.lower() in ['.xlsx', '.xls']:
        print(f"Error: File must be an Excel file (.xlsx or .xls)")
        sys.exit(1)
    
    logger.info(f"Starting Inventory Tracker for: {excel_file}")
    
    try:
        if args.once:
            # Run once and exit
            print(f"Calculating inventory for: {excel_file.name}")
            success = calculate_inventory(str(excel_file))
            
            if success:
                print("✓ Calculation completed successfully")
                sys.exit(0)
            else:
                print("✗ Calculation failed")
                sys.exit(1)
        else:
            # Watch file for changes
            watch_file(str(excel_file))
            
    except KeyboardInterrupt:
        logger.info("Interrupted by user")
        sys.exit(0)
    except Exception as e:
        logger.error(f"Fatal error: {str(e)}")
        print(f"\nFatal error: {str(e)}")
        sys.exit(1)


if __name__ == '__main__':
    main()
