# File = open('/Users/yunani/Desktop/test.txt','r')
#
# str = File.read()
#
# print(f'str : {str}')
#
# File.close()

# import time
#
# lt = time.localtime()
#
# dateStr = '[' + time.strftime('%Y-%m-%d %I:%M:%S %p') + ']'
#
# todaySchedule = input('오늘 일정 : ')
#
# file = open('/Users/yunani/Desktop/test.txt','w')
# file.write(dateStr + todaySchedule)
# file.close()

File = open('/Users/yunani/Desktop/about_python.txt','r')

str = File.read()
print(f'str : {str}')

str = str.replace('Python','파이썬',1)
print(f'str : {str}')

File = open('/Users/yunani/Desktop/about_python.txt','w')
File.write(str)
File.close()