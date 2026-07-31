"""
CodeAlpha - Task 3: Task Automation with Python Scripts
Automates extracting all email addresses from a .txt file and saving
them to another file.
Concepts used: re, os, file handling.
"""

import os
import re

EMAIL_PATTERN = re.compile(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}")


def extract_emails(input_file, output_file):
    if not os.path.isfile(input_file):
        print(f"Error: '{input_file}' does not exist.")
        return

    with open(input_file, "r", encoding="utf-8", errors="ignore") as f:
        content = f.read()

    emails_found = EMAIL_PATTERN.findall(content)
    unique_emails = sorted(set(emails_found))

    with open(output_file, "w", encoding="utf-8") as f:
        for email in unique_emails:
            f.write(email + "\n")

    print(f"Scanned '{input_file}'.")
    print(f"Found {len(unique_emails)} unique email address(es).")
    print(f"Saved to '{output_file}'.")


def main():
    print("=== Email Address Extractor ===\n")
    input_file = input("Enter path to the input .txt file: ").strip()
    output_file = input("Enter path for the output file (e.g., emails.txt): ").strip()

    if not output_file:
        output_file = "emails.txt"

    extract_emails(input_file, output_file)


if __name__ == "__main__":
    main()
