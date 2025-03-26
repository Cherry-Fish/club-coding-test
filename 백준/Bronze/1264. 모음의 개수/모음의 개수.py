while True:
    string = input()
    if string == '#':
        break
    cnt = 0
    for i in string:
        if i.lower() in "aoeiu":
            cnt += 1
        elif i in "aoeiu":
            cnt += 1
    print(cnt)