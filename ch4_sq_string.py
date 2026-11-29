class SqString:
    def __init__(self, value=""):
        self.strValue = list(value)
        self.curLen = len(self.strValue)

    def length(self):
        return self.curLen

    def charAt(self, i):
        if not 0 <= i < self.curLen:
            raise IndexError("字符下标越界")
        return self.strValue[i]

    def subString(self, begin, end):
        if not 0 <= begin < end <= self.curLen:
            raise IndexError("子串区间越界")
        return SqString(self.strValue[begin:end])

    def insert(self, i, other):
        if not 0 <= i <= self.curLen:
            raise IndexError("插入位置越界")
        self.strValue[i:i] = other.strValue
        self.curLen = len(self.strValue)

    def delete(self, begin, end):
        if not 0 <= begin < end <= self.curLen:
            raise IndexError("删除区间越界")
        del self.strValue[begin:end]
        self.curLen -= end - begin

    def concat(self, other):
        self.insert(self.curLen, other)

    def compareTo(self, other):
        for i in range(min(self.curLen, other.curLen)):
            left = self.strValue[i]
            right = other.strValue[i]
            if left < right:
                return -1
            if left > right:
                return 1

        if self.curLen < other.curLen:
            return -1
        if self.curLen > other.curLen:
            return 1
        return 0

    def __str__(self):
        return "".join(self.strValue)
