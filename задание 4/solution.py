with open("input.txt", "r", encoding="utf-8") as f, open("output.txt", "w", encoding="utf-8") as out:
    for s in f:
        if len(s.rstrip("\n")) > 20:
            out.write(s)



