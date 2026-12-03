with open("input.txt", "r", encoding="utf-8") as f:
    lines = f.readlines()

with open("input.txt", "w", encoding="utf-8") as out:
    for s in lines:
        if s.strip() != "100":
            out.write(s)


