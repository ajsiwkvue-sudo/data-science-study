

# with open(uri + 'lans.txt', 'r') as f:
#     lanlist = f.readlines()
#
# print(f'lanList : {lanlist}')

# with open(uri + 'lans.txt', 'r') as f:
#     line = f.readlines()
#
#     while line != '':
#         print(f'line: {line}')
#         line = f.readline()
scoresDic = {}
uri = '/Users/yunani/Desktop/'
with open(uri + 'scores.txt', 'r') as f:
    line = f.readline()

    while line != '':
        tempList = line.split(':')
        scoresDic[tempList[0]] = int(tempList[1].strip('\n'))
        line = f.readline()
print(scoresDic)
