file = open("class-notes.txt", "r")
print(file.read(40))
file.close()
file = open("class-notes.txt", "r")
lines = file.readlines()
file.close()
print(len(lines))
for i in range(len(lines)):
    print(i + 1, "→", lines[i].strip())
    file = open("class-notes.txt", "r")

for line in file:
    print(line.strip())

file.close()
file = open("class-notes.txt", "r")

skip_count = 0
keep_count = 0

for line in file:
    if line.startswith("SKIP"):
        skip_count += 1
    else:
        keep_count += 1

file.close()

print("Skipped:", skip_count)
print("Kept:", keep_count)
file = open("class-notes.txt", "r")

lines = file.readlines()

file.close()

output_file = open("organized-notes.txt", "w")

for line in lines:
    if line.startswith("IMPORTANT") or line.startswith("TODO"):
        output_file.write(line)

output_file.close()
file = open("organized-notes.txt", "r")

for line in file:
    print(line.strip())

file.close()