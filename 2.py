allowed = set(input('введите базу разрешенных ID ').split())
incoming = input('введите входящие ID ').split()

new_set = set()
for word in incoming:
    if word in allowed:
        print('OK')
    else:
        new_set.add(word)
        print('ADDED')