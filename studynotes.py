import os
print("================================")
print("STUDY NOTES ORGANIZER")
print("=================================")

science_notes = [
    "Plants need sunlight and water\n",
    "The Earth moves around the Sun\n",
    "Water can change into ice and steam\n"
]

maths_notes = [
    "Addition means finding the total\n",
    "Subtraction means taking away\n",
    "Multiplication is repeated addition\n"
]

with open("science-notes.txt", "w") as f:
    f.writelines(science_notes)

with open("maths-notes.txt", "w") as f:
    f.writelines(maths_notes)

print("Sample notes files created successfully.")

print("\nSTEP 2: Science Notes")

with open("science-notes.txt", "r") as f:
    for line in f:
        print(line.strip())


# ------------------------------------------
# STEP 3 - COUNT WORDS USING split()
# ------------------------------------------

print("\nSTEP 3: Word Count in Maths Notes")

with open("maths-notes.txt", "r") as f:
    for line in f:
        words = line.split()
        print(len(words), "words ->", line.strip())


# ------------------------------------------
# STEP 4 - CHECK IF MERGED FILE EXISTS
# ------------------------------------------

merged_file = "all-study-notes.txt"

print("\nSTEP 4: Checking Merged File")

if os.path.exists(merged_file):
    print(merged_file, "already exists.")
else:
    print(merged_file, "does not exist yet.")

print("\nSTEP 5: Remove Old File")

if os.path.exists(merged_file):
    os.remove(merged_file)
    print("Old merged file removed.")
else:
    print("No old merged file to remove.")

print("\nSTEP 6: Merging Files")

with open(merged_file, "w") as output:

    output.write("=== SCIENCE NOTES ===\n")

    with open("science-notes.txt", "r") as science:
        output.write(science.read())

    output.write("\n=== MATHS NOTES ===\n")

    with open("maths-notes.txt", "r") as maths:
        output.write(maths.read())

print("Science and Maths notes merged successfully.")
print("\nSTEP 7: Final Merged Study Notes")

with open(merged_file, "r") as f:
    for line in f:
        print(line.strip())
print("\n================================")
print("STUDY NOTES ORGANIZER SUMMARY")
print("================================")
print("with open() as f: Used for safe file handling.")
print("split(): Used to count words in each line.")
print("os.path.exists(): Used to check if a file exists.")
print("os.remove(): Used to delete an old file.")
print("File Merge: Science and Maths notes combined into one file.")