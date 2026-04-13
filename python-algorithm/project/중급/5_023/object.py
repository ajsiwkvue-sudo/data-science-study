class P_Class:

         def __init__(self):
             print(f'[P_Class] __init__() called!')


class C_Class(P_Class):

         def __init__(self):
             print('[C_Class] __init__() called')

             # P_Class.__init__(self)
             #super().__init__()


cls = C_Class()
