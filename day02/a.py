conversion = {
    'r': 0,
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'v': 5
}

current_num = 0
total = 0

with open("input.txt") as file:
    data = file.read()
    for char in data:
        num = conversion[char]
        distance = (num - current_num)%6
        if distance:
            total += distance
        else:
            total += 6
        current_num = num

    print(total)
