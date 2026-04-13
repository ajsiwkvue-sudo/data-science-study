def searchNumberByLineAlgorithm(ns, sn):

    searchResultIdx = - 1

    print(f'Numbers : {ns}')
    print(f'Search Number : {sn}')

    n = 0
    while True:
        if n == len(ns):
            print('search Failed')
            break
        if ns[n] == sn:
            searchResultIdx = n
            print(f'search SUCCESS!!')
            print(f'search result INDEX : {searchResultIdx}')
            break

        n += 1
    return searchResultIdx
