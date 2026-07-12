class myClass:
    __privateVar = 27
    def __privMethod(self):
        print("I'm inside class myClass")
    def hello(self):
       print(myClass.__privateVar)
foo = myClass()
foo.hello()
foo.__privMethod()


