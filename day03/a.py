with open("input.txt") as file:
    counter = 0
    coords = []
    for x, line in enumerate(file):
        for y, char in enumerate(line):
            if char == '#':
                coords.append([x,y])

    while coords:
        first = coords.pop()

        for second in coords:
            if first[0] == second[0]:
                distance = first[1] - second[1]
                third = [first[0] + distance, first[1]]
                fourth = [second[0] + distance, second[1]]

                if third in coords and fourth in coords:
                    counter += 1

                third = [first[0] - distance, first[1]]
                fourth = [second[0] - distance, second[1]]

                if third in coords and fourth in coords:
                    counter += 1

    print(counter)