with open("sample.txt") as file:
    counter = 0
    coords = []
    for x, line in enumerate(file):
        for y, char in enumerate(line):
            if char == '#':
                coords.append([x,y])

    while coords:
        first = coords.pop()
        for second in coords:
            x_distance = first[0] - second[0]
            y_distance = first[1] - second[1]
            third = [first[0] + y_distance, first[1] - x_distance]
            fourth = [second[0] + y_distance, second[1] - x_distance]

            if third in coords and fourth in coords:
                counter += 1

            third = [first[0] - y_distance, first[1] + x_distance]
            fourth = [second[0] - y_distance, second[1] + x_distance]

            if third in coords and fourth in coords:
                counter += 1
                

    print(counter/2)