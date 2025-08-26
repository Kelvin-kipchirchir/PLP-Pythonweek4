# PLP-Pythonweek4
# File Read & Write in Python

This project demonstrates basic file handling operations in Python — reading, writing, modifying, and handling missing files gracefully.

---

## 📂 Files in this project

### 1.readwrite.py
An enhanced version that:
- Checks if **`input.txt`** exists in the current directory
- If missing, creates it with some default sample text
- Reads the file content
- Converts the content to **uppercase**
- Writes the processed text into **`output.txt`**
- Prints a success message

 Advantage: No errors if `input.txt` is missing — it creates one automatically and continues processing.

---
# 🧪 Error Handling Lab – File Reader

This script demonstrates how to handle **file-related errors** in Python gracefully using `try-except`.
## 📂 File2: `errorHandler.py`

### 🔹 What it does:
1. Asks the user to input a filename.
2. Attempts to **open and read** the file.
3. Displays the file’s contents if successful.
4. Handles common errors:
   - **FileNotFoundError** → File doesn’t exist
   - **PermissionError** → No permission to read the file
   - **Other unexpected errors** → Caught and displayed

## 🚀 How to Run
1. Ensure you have Python installed (`python3 --version`).
2. Save the scripts into your project folder.
3. Run either script:
   ```bash
   python readwrite.py && errorHandler.py respectively
