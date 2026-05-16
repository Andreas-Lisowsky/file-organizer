# File Organizer

A lightweight Python automation tool that cleans up messy directories by automatically sorting files into dedicated subfolders based on their extensions.

## Features
* **Automated Categorization:** Detects file types and sorts them into Documents, Images, Data, Applications, and Archives.
* **Smart Directory Creation:** Automatically generates target subfolders if they do not exist.
* **Safe Error Handling:** Uses try-except blocks to skip locked or corrupted files without crashing the script.

## Tech Stack & Requirements
* **Language:** Python 3.10+
* **Operating System:** Windows 10
* **Core Modules:** `os`, `shutil` (Built-in Python libraries, no external installations required!)

## Setup and Usage

1. **Clone the Repository:**
   ```bash
   git clone https://github.com
   cd file-organizer
   ```

2. **Configure Your Target Folder:**
   Open `organizer.py` and update the `TARGET_PATH` variable with your specific Windows folder path. Remember to use the `r` prefix for Windows backslashes:
   ```python
   TARGET_PATH = r"C:\Users\YourUsername\Downloads"
   ```

3. **Run the Script:**
   Open Command Prompt and execute:
   ```bash
   python organizer.py
   ```

## Sorting Rules
The script matches file extensions to these specific folders:
* **Documents:** `.pdf`, `.docx`, `.txt`
* **Images:** `.jpg`, `.png`
* **Data:** `.csv`, `.xlsx`
* **Applications:** `.exe`
* **Archives:** `.zip`
