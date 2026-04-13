import ADictionary as dic

kTe = dic.KorToEng()

kTe.registWord('책', 'bok')
kTe.registWord('나비', 'butterfly')
kTe.registWord('연필', 'pencil')
kTe.registWord('학생', 'student')
kTe.registWord('선생님', 'teacher')

kTe.printWords()
kTe.updateWord('책', 'book')
kTe.printWords()

print(f'{kTe.searchWord('책')}')
print(f'{kTe.searchWord('나비')}')
print(f'{kTe.searchWord('선생님')}')

kTe.removeWord('책')
kTe.printWords()
