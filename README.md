# CodeAlpha_EmailExtractor

A **Task Automation script** built in Python as part of the CodeAlpha Python Programming Internship. This project automates extracting all email addresses from a `.txt` file and saving them to another file.

## 📋 Description
The script scans any given text file, finds all valid email addresses using a regular expression, removes duplicates, sorts them, and writes the unique list to an output file.

## 🎯 Features
- Extracts all valid email addresses from a `.txt` file
- Removes duplicate entries automatically
- Sorts results alphabetically
- Saves results to a user-specified output file
- Handles missing/invalid file paths gracefully

## 🧠 Key Concepts Used
- `re` (regular expressions)
- `os` module
- File handling

## 🚀 How to Run
```bash
python email_extractor.py
```
When prompted:
1. Enter the path to the input `.txt` file (a sample file `sample_input.txt` is included for testing).
2. Enter the desired output file name (e.g., `emails.txt`).

## 📂 Files
- `email_extractor.py` — main script
- `sample_input.txt` — sample text file with example emails for testing

## 🖥 Requirements
- Python 3.x (no external libraries needed)

---
*Submitted as part of the CodeAlpha Python Programming Internship.*
