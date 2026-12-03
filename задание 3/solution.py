word = ""

with open("input.txt", "r", encoding="utf-8") as f:
    for s in f:
        if s.strip() != "":
            word = word + s[0]

with open("output.txt", "w", encoding="utf-8") as out:
    out.write(word)

