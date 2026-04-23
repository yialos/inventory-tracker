# 🏗️ KIẾN TRÚC HỆ THỐNG

## Tổng quan

Inventory Tracker là một hệ thống real-time monitoring sử dụng kiến trúc event-driven để tự động cập nhật tồn kho khi file Excel thay đổi.

---

## 📊 Sơ đồ luồng dữ liệu

```
┌─────────────────────────────────────────────────────────────┐
│                         USER                                 │
│                  (Chỉnh sửa Excel)                          │
└────────────────────────┬────────────────────────────────────┘
                         │
                         │ 1. Edit data
                         │ 2. Save file (Ctrl+S)
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                    EXCEL FILE                                │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐   │
│  │ Onhand   │  │ Coming   │  │  Sales   │  │ RESULT   │   │
│  └──────────┘  └──────────┘  └──────────┘  └──────────┘   │
└────────────────────────┬────────────────────────────────────┘
                         │
                         │ 3. File modified event
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                   FILE WATCHER                               │
│              (watchdog.Observer)                             │
│                                                              │
│  • Monitors file system events                              │
│  • Detects file modifications                               │
│  • Debounces multiple saves (2 sec)                         │
│  • Filters temporary files (~$)                             │
└────────────────────────┬────────────────────────────────────┘
                         │
                         │ 4. Trigger calculation
                         ▼
┌─────────────────────────────────────────────────────────────┐
│              INVENTORY CALCULATOR                            │
│                                                              │
│  ┌────────────────────────────────────────────────────┐    │
│  │ Step 1: LOAD DATA                                  │    │
│  │  • Read Onhand sheet                               │    │
│  │  • Read Coming sheet                               │    │
│  │  • Read Sales sheet                                │    │
│  └────────────────────────────────────────────────────┘    │
│                         │                                    │
│                         ▼                                    │
│  ┌────────────────────────────────────────────────────┐    │
│  │ Step 2: VALIDATE DATA                              │    │
│  │  • Check required sheets exist                     │    │
│  │  • Check required columns exist                    │    │
│  │  • Validate data types                             │    │
│  └────────────────────────────────────────────────────┘    │
│                         │                                    │
│                         ▼                                    │
│  ┌────────────────────────────────────────────────────┐    │
│  │ Step 3: PREPARE DATA                               │    │
│  │  • Normalize dates (to datetime)                   │    │
│  │  • Normalize SKUs (to string)                      │    │
│  │  • Normalize quantities (to numeric)               │    │
│  │  • Add transaction types                           │    │
│  │  • Sales qty → negative                            │    │
│  └────────────────────────────────────────────────────┘    │
│                         │                                    │
│                         ▼                                    │
│  ┌────────────────────────────────────────────────────┐    │
│  │ Step 4: CALCULATE INVENTORY                        │    │
│  │  • Combine all transactions                        │    │
│  │  • Sort by SKU and Date                            │    │
│  │  • Calculate cumulative sum per SKU                │    │
│  │  • Generate result records                         │    │
│  └────────────────────────────────────────────────────┘    │
│                         │                                    │
│                         ▼                                    │
│  ┌────────────────────────────────────────────────────┐    │
│  │ Step 5: WRITE RESULTS                              │    │
│  │  • Open Excel workbook                             │    │
│  │  • Replace RESULT sheet                            │    │
│  │  • Save workbook                                   │    │
│  └────────────────────────────────────────────────────┘    │
└────────────────────────┬────────────────────────────────────┘
                         │
                         │ 5. Results written
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                    EXCEL FILE                                │
│                 (RESULT updated)                             │
└────────────────────────┬────────────────────────────────────┘
                         │
                         │ 6. User sees updated data
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                         USER                                 │
│                  (Views RESULT sheet)                        │
└─────────────────────────────────────────────────────────────┘
```

---

## 🔧 Các thành phần chính

### 1. Main Application (main.py)

**Chức năng:**
- Entry point của ứng dụng
- Parse command-line arguments
- Setup logging
- Khởi động file watcher hoặc chạy calculation một lần

**Tham số:**
- `--file`: Đường dẫn đến file Excel
- `--once`: Chạy một lần rồi thoát (không watch)
- `--log-level`: Mức độ logging (DEBUG, INFO, WARNING, ERROR)

### 2. File Watcher (file_watcher.py)

**Chức năng:**
- Theo dõi thay đổi file system
- Phát hiện khi file Excel được lưu
- Debounce để tránh tính toán nhiều lần
- Filter các file tạm (~$*.xlsx)

**Công nghệ:**
- `watchdog.Observer`: Monitor file system
- `watchdog.events.FileSystemEventHandler`: Handle events

**Debounce mechanism:**
```python
if current_time - last_modified < DEBOUNCE_DELAY:
    return  # Skip this event
```

### 3. Inventory Calculator (inventory_calculator.py)

**Chức năng:**
- Core business logic
- Đọc và validate dữ liệu
- Tính toán tồn kho lũy kế
- Ghi kết quả

**Các phương thức chính:**
- `load_data()`: Đọc 3 sheets từ Excel
- `validate_data()`: Kiểm tra cấu trúc dữ liệu
- `prepare_data()`: Chuẩn hóa dữ liệu
- `calculate_inventory()`: Tính toán cumulative inventory
- `write_results()`: Ghi kết quả vào RESULT sheet

### 4. Configuration (config.py)

**Chức năng:**
- Centralized configuration
- Dễ dàng tùy chỉnh

**Cấu hình:**
- Tên sheets
- Tên columns
- File watcher settings
- Logging settings

---

## 🔄 Luồng xử lý chi tiết

### Phase 1: Initialization

```
1. User runs: python main.py --file inventory.xlsx
2. Main validates file exists
3. Main creates InventoryFileWatcher
4. Watcher creates Observer
5. Observer starts monitoring directory
6. Initial calculation runs
```

### Phase 2: Real-time Monitoring

```
Loop forever:
  1. User edits Excel
  2. User saves file (Ctrl+S)
  3. OS generates file modified event
  4. Observer detects event
  5. ExcelFileHandler.on_modified() called
  6. Check if it's our target file
  7. Check debounce timer
  8. If OK, trigger calculation
  9. Wait for calculation to complete
  10. Display result to user
```

### Phase 3: Calculation

```
1. Load data from 3 sheets
   ├─ Read Onhand → DataFrame
   ├─ Read Coming → DataFrame
   └─ Read Sales → DataFrame

2. Validate data
   ├─ Check sheets exist
   ├─ Check columns exist
   └─ Check data types

3. Prepare data
   ├─ Normalize dates
   ├─ Normalize SKUs
   ├─ Normalize quantities
   └─ Add transaction types

4. Calculate inventory
   ├─ Combine all transactions
   ├─ Sort by SKU and Date
   ├─ Group by SKU
   └─ Calculate cumulative sum

5. Write results
   ├─ Open workbook
   ├─ Replace RESULT sheet
   └─ Save workbook
```

---

## 📊 Cấu trúc dữ liệu

### Input Data Structure

```python
# Onhand DataFrame
{
    'SKU': ['SKU001', 'SKU002', ...],
    'Qty': [100, 50, ...],
    'Date': [datetime, datetime, ...]  # Optional
}

# Coming DataFrame
{
    'SKU': ['SKU001', 'SKU002', ...],
    'Qty': [50, 100, ...],
    'ETA Date': [datetime, datetime, ...]
}

# Sales DataFrame
{
    'SKU': ['SKU001', 'SKU002', ...],
    'Qty': [30, 20, ...],
    'Delivery Date': [datetime, datetime, ...]
}
```

### Internal Data Structure

```python
# Combined transactions
{
    'Date': [datetime, datetime, ...],
    'SKU': ['SKU001', 'SKU001', ...],
    'Qty': [100, -30, 50, ...],  # Negative for sales
    'Type': ['Onhand', 'Sales', 'Coming', ...]
}
```

### Output Data Structure

```python
# Result DataFrame
{
    'Date': [datetime, datetime, ...],
    'SKU': ['SKU001', 'SKU001', ...],
    'Qty': [100, -30, 50, ...],
    'Available Stock': [100, 70, 120, ...]  # Cumulative
}
```

---

## 🎯 Thuật toán tính toán

### Cumulative Inventory Algorithm

```python
def calculate_inventory(transactions):
    results = []
    
    # Group by SKU
    for sku in unique_skus:
        sku_transactions = filter_by_sku(transactions, sku)
        
        # Sort by date
        sku_transactions = sort_by_date(sku_transactions)
        
        # Calculate cumulative sum
        cumulative = 0
        for transaction in sku_transactions:
            cumulative += transaction.qty
            
            results.append({
                'Date': transaction.date,
                'SKU': sku,
                'Qty': transaction.qty,
                'Available Stock': cumulative
            })
    
    return results
```

### Ví dụ:

**Input:**
```
SKU001: Onhand=100 (23/04), Sales=-30 (24/04), Coming=50 (25/04)
```

**Processing:**
```
Step 1: Sort by date
  [100 (23/04), -30 (24/04), 50 (25/04)]

Step 2: Calculate cumulative
  100 → cumulative = 100
  -30 → cumulative = 100 + (-30) = 70
  50  → cumulative = 70 + 50 = 120
```

**Output:**
```
Date       | Qty  | Available Stock
-----------|------|----------------
2026-04-23 | 100  | 100
2026-04-24 | -30  | 70
2026-04-25 | 50   | 120
```

---

## 🔒 Error Handling

### Validation Layers

```
Layer 1: File Level
  ├─ File exists?
  ├─ File is Excel?
  └─ File is readable?

Layer 2: Sheet Level
  ├─ Onhand sheet exists?
  ├─ Coming sheet exists?
  └─ Sales sheet exists?

Layer 3: Column Level
  ├─ Required columns exist?
  └─ Column names correct?

Layer 4: Data Level
  ├─ Dates are valid?
  ├─ Quantities are numeric?
  └─ SKUs are not empty?
```

### Error Recovery

```python
try:
    # Load data
    load_data()
except FileNotFoundError:
    log_error("File not found")
    return False
except SheetNotFoundError:
    log_error("Required sheet missing")
    return False
except ColumnNotFoundError:
    log_error("Required column missing")
    return False
except Exception as e:
    log_error(f"Unexpected error: {e}")
    return False
```

---

## 📈 Performance Optimization

### 1. Pandas Optimization
- Use vectorized operations
- Avoid iterrows() when possible
- Use efficient data types

### 2. File I/O Optimization
- Read only required sheets
- Use openpyxl engine for better performance
- Batch write operations

### 3. Debounce Mechanism
- Avoid multiple calculations for single save
- Wait 2 seconds after last modification
- Skip if already processing

### 4. Memory Management
- Process data in chunks for large files
- Release DataFrames after use
- Use garbage collection

---

## 🔍 Logging & Monitoring

### Log Levels

```
DEBUG:   Detailed information for debugging
INFO:    General information about execution
WARNING: Warning messages (non-critical)
ERROR:   Error messages (critical)
```

### Log Format

```
2026-04-23 14:30:25 - file_watcher - INFO - File modified: inventory.xlsx
2026-04-23 14:30:25 - inventory_calculator - INFO - Loading data...
2026-04-23 14:30:26 - inventory_calculator - INFO - Loaded: 5 onhand, 5 coming, 5 sales
2026-04-23 14:30:26 - inventory_calculator - INFO - Calculating inventory...
2026-04-23 14:30:27 - inventory_calculator - INFO - Writing results...
2026-04-23 14:30:27 - inventory_calculator - INFO - Processing completed successfully
```

---

## 🚀 Scalability

### Current Capacity
- File size: Up to 100MB
- Rows: Up to 100,000 per sheet
- SKUs: Unlimited
- Processing time: <5 seconds for 10k rows

### Future Improvements
- Parallel processing for multiple SKUs
- Database backend for large datasets
- Caching mechanism
- Incremental updates (only changed data)

---

## 🔐 Security Considerations

### Data Privacy
- All data processed locally
- No network communication
- No data sent to external servers

### File Access
- Read-only access to source sheets
- Write access only to RESULT sheet
- No modification of original data

### Input Validation
- Validate all user inputs
- Sanitize file paths
- Check data types and ranges

---

## 🎓 Design Patterns

### 1. Observer Pattern
- File Watcher observes file system
- Triggers calculation on changes

### 2. Strategy Pattern
- Different calculation strategies
- Easy to add new calculation methods

### 3. Template Method Pattern
- process() method defines workflow
- Subclasses can override specific steps

### 4. Singleton Pattern
- Configuration is singleton
- Shared across all modules

---

## 📚 Dependencies

```
pandas>=2.0.0        # Data manipulation
openpyxl>=3.1.0      # Excel I/O
watchdog>=3.0.0      # File system monitoring
python-dateutil>=2.8.0  # Date parsing
```

---

## 🔄 Future Architecture

### Phase 2: Web Dashboard

```
┌─────────────┐
│   Browser   │
└──────┬──────┘
       │ HTTP
       ▼
┌─────────────┐
│  Web Server │ (Flask/FastAPI)
└──────┬──────┘
       │
       ▼
┌─────────────┐
│  Calculator │ (Current system)
└──────┬──────┘
       │
       ▼
┌─────────────┐
│   Database  │ (PostgreSQL)
└─────────────┘
```

### Phase 3: Microservices

```
┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│   API GW    │────▶│  Auth Svc   │     │  Notify Svc │
└──────┬──────┘     └─────────────┘     └─────────────┘
       │
       ├────────────┬────────────┬────────────┐
       ▼            ▼            ▼            ▼
┌─────────────┐ ┌─────────────┐ ┌─────────────┐ ┌─────────────┐
│  Calc Svc   │ │ Forecast Svc│ │  Report Svc │ │  Alert Svc  │
└─────────────┘ └─────────────┘ └─────────────┘ └─────────────┘
```

---

Tài liệu này mô tả kiến trúc hiện tại và hướng phát triển tương lai của Inventory Tracker.
