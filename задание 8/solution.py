months = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

with open("input.txt", "r", encoding="utf-8") as f:
    steps = []
    for s in f:
        steps.append(int(s))

with open("output.txt", "w", encoding="utf-8") as out:
    day = 0
    for m in months:
        avg = sum(steps[day : day + m]) / m
        out.write(str(avg) + "\n")
        day = day + m


