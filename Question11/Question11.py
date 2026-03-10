import os
def compare_files(file1_path, file2_path):
    with open(file1_path, 'r') as f1, open(file2_path, 'r') as f2:
        file1_lines = f1.readlines()
        file2_lines = f2.readlines()

    # Get the max length to avoid missing lines if files are different sizes
    max_len = max(len(file1_lines), len(file2_lines))

    for i in range(max_len):
        line1 = file1_lines[i].strip() if i < len(file1_lines) else "[EOF]"
        line2 = file2_lines[i].strip() if i < len(file2_lines) else "[EOF]"

        if line1 != line2:
            print(f"Difference at line {i + 1}:")
            print(f"  {file1_path}: {line1}")
            print(f"  {file2_path}: {line2}")

# Usage
compare_files('File1.txt', 'File2.txt')
