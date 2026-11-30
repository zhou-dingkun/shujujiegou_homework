import sys


class SqString:
    def __init__(self, s=''):
        self.strValue = list(s)
        self.curLen = len(s)

    def length(self):
        return self.curLen

    def charAt(self, i):
        if i < 0 or i >= self.curLen:
            return None
        return self.strValue[i]

    def subString(self, begin, end):
        if begin < 0 or end > self.curLen or begin >= end:
            return None
        result = []
        for k in range(begin, end):
            result.append(self.strValue[k])
        return ''.join(result)


def main():
    lines = sys.stdin.read().splitlines()
    s = SqString(lines[0].strip())

    for line in lines[1:]:
        line = line.strip()
        if line == '':
            continue

        parts = line.split()
        cmd = parts[0]

        if cmd == 'END':
            break
        elif cmd == 'LEN':
            print(s.length())
        elif cmd == 'AT':
            ch = s.charAt(int(parts[1]))
            if ch is None:
                print('ERROR')
            else:
                print(ch)
        elif cmd == 'SUB':
            sub = s.subString(int(parts[1]), int(parts[2]))
            if sub is None:
                print('ERROR')
            else:
                print(sub)


if __name__ == '__main__':
    main()