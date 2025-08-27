# file_read_write.py

# Step 1: Read from input.txt
with open("input.txt", "r") as infile:
    lines = infile.readlines()

# Step 2: Modify each line (example: reverse the text)
modified_lines = [line[::-1] for line in lines]

# Step 3: Write to output.txt
with open("output.txt", "w") as outfile:
    outfile.writelines(modified_lines)

# Step 4: Success message
print("✅ Modified content written to output.txt")
