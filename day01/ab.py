with open("input.txt") as file:
    counter = {}
    for line in file:
        data = int(line.strip())
        if data in counter:
            counter[data] += 1
        else:
            counter[data] = 1
            
    print(counter)
    for key in sorted(counter, key=counter.get):
        print(key)