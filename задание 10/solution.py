months = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

with open("input.txt", "r", encoding="utf-8") as f:
    lines = f.readlines()

d1, m1 = lines[0].split(".")
now = sum(months[:int(m1) - 1]) + int(d1)
n = int(lines[1])

with open("output.txt", "w", encoding="utf-8") as out:
    for i in range(2, 2 + n):
        box, date = lines[i].split()
        d2, m2 = date.split(".")
        past = sum(months[:int(m2) - 1]) + int(d2)

        if now - past > 3:
            out.write(box + "\n")

