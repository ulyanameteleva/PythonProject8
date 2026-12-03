with open("input.txt", "r", encoding="utf-8") as f:
    lines = f.readlines()

try:
    n = int(lines[0])
    if len(lines) - 1 == n:
        ans = "YES"
    else:
        ans = "NO"

except ValueError:
    ans = "ERROR"

with open("output.txt", "w", encoding="utf-8") as out:
    out.write(ans)

