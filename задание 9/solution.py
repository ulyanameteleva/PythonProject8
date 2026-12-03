import os

if not os.path.exists("simple"):
    os.mkdir("simple")

with open("input.txt", "r", encoding="utf-8") as f:
    lines = f.readlines()

with open("simple/output.txt", "w", encoding="utf-8") as out:
    for i in range(1, len(lines), 2):
        out.write(lines[i])

