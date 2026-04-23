"""
File watcher to monitor Excel file changes and trigger recalculation
"""
import time
import logging
from pathlib import Path
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
from inventory_calculator import calculate_inventory
from config import DEBOUNCE_DELAY

logger = logging.getLogger(__name__)


class ExcelFileHandler(FileSystemEventHandler):
    """Handle Excel file modification events"""
    
    def __init__(self, excel_file: str):
        self.excel_file = Path(excel_file).resolve()
        self.last_modified = 0
        self.processing = False
        
    def on_modified(self, event):
        """Called when file is modified"""
        if event.is_directory:
            return
        
        # Check if it's our target file
        event_path = Path(event.src_path).resolve()
        
        # Excel creates temporary files, ignore them
        if event_path.name.startswith('~$'):
            return
        
        if event_path != self.excel_file:
            return
        
        # Debounce - avoid processing multiple times for single save
        current_time = time.time()
        if current_time - self.last_modified < DEBOUNCE_DELAY:
            return
        
        if self.processing:
            logger.info("Already processing, skipping this event")
            return
        
        self.last_modified = current_time
        self.processing = True
        
        try:
            logger.info(f"File modified: {self.excel_file.name}")
            logger.info("Recalculating inventory...")
            
            # Wait a bit to ensure file is fully written
            time.sleep(0.5)
            
            # Process the file
            success = calculate_inventory(str(self.excel_file))
            
            if success:
                logger.info("✓ Inventory recalculated successfully")
                print(f"\n✓ Inventory updated at {time.strftime('%H:%M:%S')}")
            else:
                logger.error("✗ Failed to recalculate inventory")
                print(f"\n✗ Error updating inventory at {time.strftime('%H:%M:%S')}")
                
        except Exception as e:
            logger.error(f"Error processing file: {str(e)}")
            print(f"\n✗ Error: {str(e)}")
        finally:
            self.processing = False


class InventoryFileWatcher:
    """Watch Excel file for changes and trigger recalculation"""
    
    def __init__(self, excel_file: str):
        self.excel_file = Path(excel_file).resolve()
        self.observer = None
        self.event_handler = None
        
        # Validate file exists
        if not self.excel_file.exists():
            raise FileNotFoundError(f"Excel file not found: {self.excel_file}")
        
        logger.info(f"Initialized watcher for: {self.excel_file}")
    
    def start(self):
        """Start watching the file"""
        try:
            # Create event handler
            self.event_handler = ExcelFileHandler(str(self.excel_file))
            
            # Create observer
            self.observer = Observer()
            
            # Watch the directory containing the file
            watch_dir = str(self.excel_file.parent)
            self.observer.schedule(self.event_handler, watch_dir, recursive=False)
            
            # Start observer
            self.observer.start()
            
            logger.info(f"Started watching: {self.excel_file.name}")
            print(f"\n{'='*60}")
            print(f"📊 Inventory Tracker Started")
            print(f"{'='*60}")
            print(f"Watching: {self.excel_file.name}")
            print(f"Location: {self.excel_file.parent}")
            print(f"\nThe tool will automatically recalculate inventory when you:")
            print(f"  • Edit Onhand sheet")
            print(f"  • Edit Coming sheet")
            print(f"  • Edit Sales sheet")
            print(f"\nResults will be updated in the RESULT sheet.")
            print(f"\nPress Ctrl+C to stop...")
            print(f"{'='*60}\n")
            
            # Run initial calculation
            print("Running initial calculation...")
            if calculate_inventory(str(self.excel_file)):
                print("✓ Initial calculation completed\n")
            else:
                print("✗ Initial calculation failed\n")
            
            # Keep running
            try:
                while True:
                    time.sleep(1)
            except KeyboardInterrupt:
                self.stop()
                
        except Exception as e:
            logger.error(f"Error starting watcher: {str(e)}")
            raise
    
    def stop(self):
        """Stop watching the file"""
        if self.observer:
            self.observer.stop()
            self.observer.join()
            logger.info("Stopped watching file")
            print("\n\n📊 Inventory Tracker Stopped")
            print("Thank you for using Inventory Tracker!\n")


def watch_file(excel_file: str):
    """Convenience function to start watching a file"""
    watcher = InventoryFileWatcher(excel_file)
    watcher.start()
