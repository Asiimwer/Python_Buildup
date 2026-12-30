LIST = {}
while True:
    try:
        item = input("Item: ").strip()
        
        if item in LIST:
            LIST[item] += 1
        else:
            LIST[item] = 1
    except EOFError:
        
        for items in sorted(LIST):
            print(LIST[items],items.upper())
        break
