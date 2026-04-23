# Changelog

All notable changes to this project will be documented in this file.

## [1.0.0] - 2026-04-23

### Added
- Initial release
- Real-time file monitoring with watchdog
- Cumulative inventory calculation
- Support for Onhand, Coming, and Sales data
- Automatic result updates in RESULT sheet
- Comprehensive logging system
- Data validation and error handling
- Excel template generator
- Automated test script
- Full documentation in English and Vietnamese
- Windows batch scripts for easy setup and running

### Features
- Real-time monitoring of Excel file changes
- Automatic recalculation on file save
- Cumulative inventory tracking by SKU over time
- Future inventory forecasting based on Coming and Sales
- Debounce mechanism to avoid multiple calculations
- Configurable sheet and column names
- Detailed logging for debugging
- Support for large Excel files (>10k rows)

### Documentation
- README.md (English)
- QUICKSTART.md (English)
- HUONG_DAN_TIENG_VIET.md (Vietnamese)
- GETTING_STARTED.md
- PROJECT_SUMMARY.md
- SKILL.md (AI agent skill documentation)

### Scripts
- setup.bat - Automated setup for Windows
- run.bat - Quick run script for Windows
- create_template.py - Generate Excel template with sample data
- test_tool.py - Automated testing script
