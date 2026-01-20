# File Management System using Python

A Python-based utility that **automatically organizes files** into folders based on their file extensions.  
The system supports **one-time batch sorting** as well as **real-time automation** using the Watchdog library, with logging for all operations.

---

## Features

- Automatically sorts files into folders:
  - Documents
  - Images
  - Audio
  - Videos
  - Executables
  - Spreadsheets
  - Others
- Performs **initial batch sorting** for existing files
- Enables **real-time file organization** using Watchdog
- Creates destination folders if they don’t exist
- Safely handles **duplicate filenames** using timestamps (no overwriting)
- Skips files with no extension
- Applies a short delay before processing newly created files to avoid Windows file-lock errors
- Generates a detailed log file (`main.log`)
- Includes a dummy folder generator for testing
---

## 📂 Project Structure
```
file-management-system/
├── main.py # Batch sorting + real-time Watchdog automation
├── dummy_generator.py # Generates dummy files for testing
├── main.log # Auto-generated log file
├── dummy_folder/ # Test directory (generated)
└── README.md
```
## How to Run

### 1. Generate Dummy Files (Optional) 

```bash
python dummy_generator.py
```
This script generates a test folder containing files with multiple extensions to simulate a real-world scenario.

### 2. Run the File Management System

```bash
python main.py
```
When prompted, enter the path of the directory you want to organize

After the initial sorting, the script continues running and automatically organizes any new files added to the directory in real time.
Stop the program using Ctrl + C.

## Duplicate Filename Handling
If a file with the same name already exists in the destination folder, the script does not overwrite it.
Instead, it appends a timestamp to the new file name.

Example:
```bash
report.pdf
report-20260119_155102.pdf
```
This behavior ensures data safety and is logged as a WARNING.

## File Categories

- Documents: pdf, docx, txt
- Images: jpg, jpeg, png
- Audio: mp3, wav
- Videos: mp4, mkv
- Executables: exe, msi
- Spreadsheets: xlsx, csv
- Others: all unsupported extensions

## Logging
All actions performed by the script are recorded in main.log, including:

- Script start
- Target directory selection
- Folder creation
- File movement
- Duplicate file handling
- Skipped files

Example log entry:
```text
2026-01-19 15:51:00 :- INFO - test_file_1.pdf moved to Documents
```
## Real-Time Automation (Watchdog)

After completing the initial batch sorting, the script uses the Watchdog library to monitor the target directory.

- Detects newly created files instantly
- Processes files one at a time as they appear
- Applies a short delay to avoid Windows file-lock issues during file copy
- Automatically sorts new files without restarting the script

Note: A short delay is intentionally used to ensure files are fully copied before processing on Windows systems.

## Tech Stack
Python 3

Libraries:

- os
- shutil
- logging
- datetime
- watchdog

## Future Improvements
Configurable delay for large file handling

CLI arguments 

GUI interface
