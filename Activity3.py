class Point:
    def __init__(self, x, y):
        self.__x = x
        self.__y = y
    def getX(self):
        return self.__x
    def getY(self):
        return self.__y
p = Point(5, 7)
print("({}, {})".format(p.getX(), p.getY()))