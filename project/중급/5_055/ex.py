import book as bk

myBRepository = bk.BookRepository()

myBRepository.registBook(bk.Book('python', 20000, '1234567890'))
myBRepository.registBook(bk.Book('python', 20000, '1234567890'))

myBRepository.printBooksInfo()
