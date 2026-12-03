try:
    with open("input.txt", "r", encoding="utf-8") as f:
        nums = f.read().split()

    a = int(nums[0])
    b = int(nums[1])
    c = int(nums[2])
    res = a / b + c

    with open("output.txt", "w", encoding="utf-8") as out:
        out.write(str(res))

except ValueError:
    with open("output.txt", "w", encoding="utf-8") as out:
        out.write("Ошибка: в файле должны быть целые числа")

except ZeroDivisionError:
    with open("output.txt", "w", encoding="utf-8") as out:
        out.write("Ошибка: деление на ноль")

