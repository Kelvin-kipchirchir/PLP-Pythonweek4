import os

filename = "input.txt"

# Step 1: Ensure input.txt exists (create if missing)
if not os.path.exists(filename):
    with open(filename, "w") as infile:
        infile.write("Hello World!\nThis is a new file.\nLearning Python is fun!\n")
    print(f"'{filename}' was not found, so it has been created with sample text.")

# Step 2: Read contents of input.txt
with open(filename, "r") as infile:
    content = infile.read()

# Step 3: Modify (convert to uppercase)
modified_content = content.upper()

# Step 4: Write to output.txt
with open("output.txt", "w") as outfile:
    outfile.write(modified_content)

print("File processed successfully! Check output.txt")
