import os
import numpy as np

final_dict = {}

with open("File1.txt", 'r') as file1:
    # Read the entire file1 and split it into a list of words
    content = file1.read()
    words = content.split()

    for i in words:
        final_dict[i] = len(i) 

print("The_final_dict", final_dict)
# We can write it to a file1 as well
with open ("File2.txt", 'w') as file2:
    file2.write(str(final_dict))
