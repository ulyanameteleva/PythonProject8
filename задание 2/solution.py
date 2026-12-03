with open("input.txt", "r", encoding="utf-8") as f, open("output.txt", "w", encoding="utf-8") as out:
    for s in f:
        if s[0] == "A" or s[0] == "a":
            out.write(s)

