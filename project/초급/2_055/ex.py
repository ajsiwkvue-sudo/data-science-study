for i in range(1, 6):
    for j in range(5 - i):
        print(' ', end=' ')
    for j1 in range(i * 2 - 1):
        print('*', end=' ')
    print()
for i1 in range(5, 0 , -1):
    for j1 in range(5 - i1):
        print(' ', end=' ')
    for j2 in range(i1 * 2 -1):
        print('*', end=' ')
    print()