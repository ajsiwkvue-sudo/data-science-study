# languages = ['c/c++', 'java', 'c#', 'python', 'javascript']

uri = '/Users/yunani/Desktop/'
# with open(uri + 'languages.txt', 'a') as f:
#         # f.write(item)
#         # f.write('\n')
#     f.writelines(item + '\n' for item in languages)

# with open(uri + 'languages.txt', 'r') as f:
#     print(f.read())

scoresDic = {'kor' : 84, 'eng' : 90, 'mat' : 92, 'sci' :79, 'his' : 82}
for key in scoresDic.keys():
    with open(uri + 'scoreDic.txt', 'a') as f:
        f.write(key + '\t:' + str(scoresDic[key]) + '\n')