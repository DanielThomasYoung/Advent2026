from time import sleep

with open("input.txt") as file:
    total = 0
    raw_data = file.read()
    data = raw_data.replace('\n','').strip()
    print(data)
    sub_length = 1
    mismatch = False

    while True:
        for i in range(sub_length):
            if mismatch:
                break

            store = '?'
            pos = i
            while pos < len(data):
                matching = False
                char = data[pos]

                if char == store or char == '?':
                    matching = True
                if store == '?':
                    store = char
                    matching = True

                if matching == True:
                    pos += sub_length
                else:
                    mismatch = True
                    break

        if mismatch:
            sub_length += 1
            mismatch = False
        else:
            total += sub_length
            break

    print(total)


